from __future__ import annotations

from typing import Any

from checkov.kubernetes.graph_builder.graph_components.edge_builders.K8SEdgeBuilder import K8SEdgeBuilder
from checkov.kubernetes.graph_builder.graph_components.blocks import KubernetesBlock
from checkov.kubernetes.kubernetes_utils import remove_metadata_from_attribute

# labels Cilium leaves out of pod identities by default, plus the ones it derives itself
IGNORED_LABELS = (
    "io.kubernetes", "kubernetes.io", "statefulset.kubernetes.io/pod-name", "apps.kubernetes.io/pod-index",
    "batch.kubernetes.io/job-completion-index", "batch.kubernetes.io/controller-uid", "k8s.io",
    "pod-template-generation", "pod-template-hash", "controller-revision-hash", "annotation", "controller-uid",
    "etcd_node", "topology.kubernetes.io", "io.cilium.k8s.",
)


class NetworkPolicyEdgeBuilder(K8SEdgeBuilder):

    @staticmethod
    def should_search_for_edges(vertex: KubernetesBlock) -> bool:
        return vertex.attributes.get("kind") == "NetworkPolicy" or NetworkPolicyEdgeBuilder._is_cilium_policy(vertex)

    @staticmethod
    def _is_cilium_policy(vertex: KubernetesBlock) -> bool:
        api_version = vertex.attributes.get("apiVersion")
        return (vertex.attributes.get("kind") == "CiliumNetworkPolicy"
                and isinstance(api_version, str) and api_version.startswith("cilium.io/"))

    @staticmethod
    def find_connections(vertex: KubernetesBlock, vertices: list[KubernetesBlock]) -> list[int]:
        """
        this edge builder is a specific case of LabelSelectorEdgeBuilder with 2 differences:
        1. it applies only to NetworkPolicy resources that connect to Pod resources
        2. it handles a wildcard that attaches a NetworkPolicy resource to all pods. for example:

        apiVersion: networking.k8s.io/v1
        kind: NetworkPolicy
        metadata:
          name: default-deny-ingress
        spec:
          podSelector: {}
          policyTypes:
          - Ingress
        """

        if NetworkPolicyEdgeBuilder._is_cilium_policy(vertex):
            return NetworkPolicyEdgeBuilder._find_cilium_connections(vertex, vertices)
        connections: list[int] = []
        for potential_pod_index, potential_vertex in enumerate(vertices):
            if potential_vertex.id == vertex.id or potential_vertex.attributes.get("kind") != "Pod":
                continue

            network_policy = vertex
            pod = potential_vertex

            pod_spec = network_policy.attributes.get("spec", {})
            if pod_spec is None:
                continue
            pod_selector = pod_spec.get("podSelector")
            if not pod_selector:
                continue
            match_labels = pod_selector.get("matchLabels")
            remove_metadata_from_attribute(match_labels)

            # the network policy has specific pod labels
            if match_labels and pod.metadata is not None and pod.metadata.labels is not None:
                pod_labels = pod.metadata.labels
                if len(match_labels) > len(pod_labels):
                    continue
                # find shared label between the inspected vertex and the iterated potential vertex
                shared_labels = [k for k in match_labels if k in pod_labels and match_labels[k] == pod_labels[k]]
                if len(shared_labels) == len(match_labels):
                    connections.append(potential_pod_index)
            # the network policy has a podSelector property with no labels and should apply for all pods
            else:
                connections.append(potential_pod_index)

        return connections

    @staticmethod
    def _find_cilium_connections(policy: KubernetesBlock, vertices: list[KubernetesBlock]) -> list[int]:
        """
        CiliumNetworkPolicy selects pods with spec.endpointSelector (or specs[*].endpointSelector)
        instead of spec.podSelector, and only applies to pods in its own namespace.
        An empty endpointSelector ({}) selects all pods in that namespace.
        """
        connections: list[int] = []
        policy_spec = policy.attributes.get("spec")
        specs = policy.attributes.get("specs")
        selectors: list[Any] = []
        if isinstance(policy_spec, dict) and "endpointSelector" in policy_spec:
            selectors.append(policy_spec["endpointSelector"])
        if isinstance(specs, list):
            selectors.extend(s["endpointSelector"] for s in specs if isinstance(s, dict) and "endpointSelector" in s)
        policy_namespace = NetworkPolicyEdgeBuilder._namespace(policy)
        if not selectors or policy_namespace is None:
            return connections

        for index, pod in enumerate(vertices):
            if pod.attributes.get("kind") != "Pod" or NetworkPolicyEdgeBuilder._namespace(pod) != policy_namespace:
                continue
            labels = pod.attributes.get("metadata")
            labels = labels.get("labels") if isinstance(labels, dict) else None
            pod_labels = dict(labels) if isinstance(labels, dict) else {}
            remove_metadata_from_attribute(pod_labels)
            if any(NetworkPolicyEdgeBuilder._cilium_selector_matches(sel, pod_labels) for sel in selectors):
                connections.append(index)
        return connections

    @staticmethod
    def _namespace(vertex: KubernetesBlock) -> str | None:
        metadata = vertex.attributes.get("metadata")
        namespace = metadata.get("namespace") if isinstance(metadata, dict) else None
        if namespace is None or namespace == "":
            return "default"
        return namespace if isinstance(namespace, str) else None

    @staticmethod
    def _cilium_selector_matches(selector: Any, pod_labels: dict[str, Any]) -> bool:
        # Cilium prefixes a pod's own labels with "k8s:", which is optional in selectors.
        # "any:" matches labels from any source, including the pod's own. Other sources fail closed.
        def label(k: Any) -> str | None:
            if not isinstance(k, str):
                return None
            key = k.removeprefix("k8s:")
            if key == k:
                key = k.removeprefix("any:")
            # other label sources, and labels Cilium derives itself, are not pod metadata labels
            if not key or ":" in key or key.startswith(IGNORED_LABELS) or "beta.kubernetes.io" in key:
                return None
            return key

        line_fields = ("__startline__", "__endline__")
        if not isinstance(selector, dict) or any(k not in ("matchLabels", "matchExpressions", *line_fields) for k in selector):
            return False
        match_labels = selector.get("matchLabels")
        match_expressions = selector.get("matchExpressions")
        match_labels = {} if match_labels is None else match_labels
        match_expressions = [] if match_expressions is None else match_expressions
        if not isinstance(match_labels, dict) or not isinstance(match_expressions, list):
            return False

        for k, v in match_labels.items():
            if k in line_fields:
                continue
            k = label(k)
            if k is None or not isinstance(v, str) or pod_labels.get(k) != v:
                return False
        for expr in match_expressions:
            if not isinstance(expr, dict) or any(e not in ("key", "operator", "values", *line_fields) for e in expr):
                return False
            k, op, values = label(expr.get("key")), expr.get("operator"), expr.get("values")
            if k is None:
                return False
            if op in ("In", "NotIn"):
                if not isinstance(values, list) or not values or not all(isinstance(v, str) for v in values):
                    return False
                if op == "In" and (k not in pod_labels or pod_labels[k] not in values):
                    return False
                if op == "NotIn" and pod_labels.get(k) in values:
                    return False
            elif op in ("Exists", "DoesNotExist"):
                if values is not None and values != []:
                    return False
                if (op == "Exists") != (k in pod_labels):
                    return False
            else:
                return False
        return True
