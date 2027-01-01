from __future__ import annotations

import json
import os
import unittest
import warnings
from pathlib import Path
from typing import Any

import pytest
import yaml

from checkov.common.checks_infra.checks_parser import GraphCheckParser
from checkov.common.checks_infra.registry import Registry
from checkov.common.models.enums import CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.terraform import checks
from checkov.terraform.runner import Runner


class TestYamlPolicies(unittest.TestCase):
    def setUp(self) -> None:
        warnings.filterwarnings("ignore", category=ResourceWarning)
        warnings.filterwarnings("ignore", category=DeprecationWarning)

    def test_DatabricksWorkspaceDBFSRootCustomerManagedKey(self):
        self.go("DatabricksWorkspaceDBFSRootEncryptedWithCustomerManagedKey")

    def test_KmsKeyPolicyIsDefined(self):
        self.go("KmsKeyPolicyIsDefined")

    def test_NetworkFirewallHasLogging(self):
        self.go("NetworkFirewallHasLogging")

    def test_SecretsAreRotated(self):
        self.go("SecretsAreRotated")

    def test_S3BucketLifecycle(self):
        self.go("S3BucketLifecycle")

    def test_AccessControlGroupRuleDefine(self):
        self.go("AccessControlGroupRuleDefine")

    def test_S3BucketEventNotifications(self):
        self.go("S3BucketEventNotifications")

    def test_ADORepositoryHasMinTwoReviewers(self):
        self.go("ADORepositoryHasMinTwoReviewers")

    def test_VPCPeeringRouteTableOverlyPermissive(self):
        self.go("VPCPeeringRouteTableOverlyPermissive")

    def test_S3NotAllowAccessToAllAuthenticatedUsers(self):
        self.go("S3NotAllowAccessToAllAuthenticatedUsers")

    def test_CloudFrontHasCustomSSLCertificate(self):
        self.go("CloudFrontHasCustomSSLCertificate")

    def test_CodecommitApprovalRulesAttached(self):
        self.go("CodecommitApprovalRulesAttached")

    def test_RepositoryHasBranchProtection(self):
        self.go("RepositoryHasBranchProtection")

    def test_VPCHasFlowLog(self):
        self.go("VPCHasFlowLog")

    def test_APIGatewayEndpointsUsesCertificateForAuthentication(self):
        self.go("APIGatewayEndpointsUsesCertificateForAuthentication")

    def test_APIGatewayRequestParameterValidationEnabled(self):
        self.go("APIGatewayRequestParameterValidationEnabled")

    def test_CloudFrontUsesSecureProtocolsForHTTPS(self):
        self.go("CloudFrontUsesSecureProtocolsForHTTPS")

    def test_EMRClusterHasSecurityConfiguration(self):
        self.go("EMRClusterHasSecurityConfiguration")

    def test_OpenSearchDomainHasFineGrainedControl(self):
        self.go("OpenSearchDomainHasFineGrainedControl")

    def test_VPCHasRestrictedSG(self):
        self.go("VPCHasRestrictedSG")

    def test_APIGWLoggingLevelsDefinedProperly(self):
        self.go("APIGWLoggingLevelsDefinedProperly")

    def test_GuardDutyIsEnabled(self):
        self.go("GuardDutyIsEnabled")

    def test_SGAttachedToResource(self):
        self.go("SGAttachedToResource")

    def test_EC2InstanceHasIAMRoleAttached(self):
        self.go("EC2InstanceHasIAMRoleAttached")

    def test_StorageContainerActivityLogsNotPublic(self):
        self.go("StorageContainerActivityLogsNotPublic")

    def test_StorageCriticalDataEncryptedCMK(self):
        self.go("StorageCriticalDataEncryptedCMK")

    def test_VAconfiguredToSendReports(self):
        self.go("VAconfiguredToSendReports")

    def test_AWSConfigRecorderEnabled(self):
        self.go("AWSConfigRecorderEnabled")

    def test_CLoudFrontS3OriginConfigWithOAI(self):
        self.go("CLoudFrontS3OriginConfigWithOAI")

    def test_CloudFrontWebACLConfiguredWIthLog4jVulnerability(self):
        self.go("CloudFrontWebACLConfiguredWIthLog4jVulnerability")

    def test_ConfigRecorderRecordsAllGlobalResources(self):
        self.go("ConfigRecorderRecordsAllGlobalResources")

    def test_DMSEndpointHaveSSLConfigured(self):
        self.go("DMSEndpointHaveSSLConfigured")

    def test_ElastiCacheRedisConfiguredAutomaticFailOver(self):
        self.go("ElastiCacheRedisConfiguredAutomaticFailOver")

    def test_VAconfiguredToSendReportsToAdmins(self):
        self.go("VAconfiguredToSendReportsToAdmins")

    def test_VAisEnabledInStorageAccount(self):
        self.go("VAisEnabledInStorageAccount")

    def test_VAsetPeriodicScansOnSQL(self):
        self.go("VAsetPeriodicScansOnSQL")

    def test_CloudFrontHasResponseHeadersPolicy(self):
        self.go("CloudFrontHasResponseHeadersPolicy")

    def test_CloudtrailHasCloudwatch(self):
        self.go("CloudtrailHasCloudwatch")

    def test_S3BucketHasPublicAccessBlock(self):
        self.go("S3BucketHasPublicAccessBlock")

    def test_AccessToPostgreSQLFromAzureServicesIsDisabled(self):
        self.go("AccessToPostgreSQLFromAzureServicesIsDisabled")

    def test_AzureActiveDirectoryAdminIsConfigured(self):
        self.go("AzureActiveDirectoryAdminIsConfigured")

    def test_DisableAccessToSqlDBInstanceForRootUsersWithoutPassword(self):
        self.go("DisableAccessToSqlDBInstanceForRootUsersWithoutPassword")

    def test_GCPProjectHasNoLegacyNetworks(self):
        self.go("GCPProjectHasNoLegacyNetworks")

    def test_GCPDocumentAIProcessorEncryptedWithCMK(self):
        self.go("GCPDocumentAIProcessorEncryptedWithCMK")

    def test_GCPDocumentAIWarehouseLocationEncryptedWithCMK(self):
        self.go("GCPDocumentAIWarehouseLocationEncryptedWithCMK")

    def test_GCPVertexInstanceEncryptedWithCMK(self):
        self.go("GCPVertexInstanceEncryptedWithCMK")

    def test_GCPVertexAIEndpointEncryptedWithCMK(self):
        self.go("GCPVertexAIEndpointEncryptedWithCMK")

    def test_GCPVertexAIFeaturestoreEncryptedWithCMK(self):
        self.go("GCPVertexAIFeaturestoreEncryptedWithCMK")

    def test_GCPVertexAITensorboardEncryptedWithCMK(self):
        self.go("GCPVertexAITensorboardEncryptedWithCMK")

    def test_GCPVertexWorkbenchInstanceEncryptedWithCMK(self):
        self.go("GCPVertexWorkbenchInstanceEncryptedWithCMK")

    def test_GCPVertexWorkbenchInstanceNoPublicIp(self):
        self.go("GCPVertexWorkbenchInstanceNoPublicIp")

    def test_GCRContainerVulnerabilityScanningEnabled(self):
        self.go("GCRContainerVulnerabilityScanningEnabled")

    def test_AzureDataFactoriesEncryptedWithCustomerManagedKey(self):
        self.go("AzureDataFactoriesEncryptedWithCustomerManagedKey")

    def test_AzureUnattachedDisksAreEncrypted(self):
        self.go("AzureUnattachedDisksAreEncrypted")

    def test_AzureNetworkInterfacePublicIPAddressId(self):
        self.go("AzureNetworkInterfacePublicIPAddressId")

    def test_AzureAntimalwareIsConfiguredWithAutoUpdatesForVMs(self):
        self.go("AzureAntimalwareIsConfiguredWithAutoUpdatesForVMs")

    def test_ALBRedirectsHTTPToHTTPS(self):
        self.go("ALBRedirectsHTTPToHTTPS")

    def test_GCPLogBucketsConfiguredUsingLock(self):
        self.go("GCPLogBucketsConfiguredUsingLock")

    def test_CloudFunctionSecureHTTPTrigger(self):
        self.go("CloudFunctionSecureHTTPTrigger")

    def test_GCPAuditLogsConfiguredForAllServicesAndUsers(self):
        self.go("GCPAuditLogsConfiguredForAllServicesAndUsers")

    def test_GCPKMSCryptoKeysAreNotPubliclyAccessible(self):
        self.go("GCPKMSCryptoKeysAreNotPubliclyAccessible")

    def test_VirtualMachinesUtilizingManagedDisks(self):
        self.go("VirtualMachinesUtilizingManagedDisks")

    def test_RDSClusterHasBackupPlan(self):
        self.go("RDSClusterHasBackupPlan")

    def test_EBSAddedBackup(self):
        self.go("EBSAddedBackup")

    def test_AMRClustersNotOpenToInternet(self):
        self.go("AMRClustersNotOpenToInternet")

    def test_AutoScallingEnabledELB(self):
        self.go("AutoScallingEnabledELB")

    def test_AutoScalingEnabledLB(self):
        self.go("AutoScalingEnabledLB")

    def test_IAMGroupHasAtLeastOneUser(self):
        self.go("IAMGroupHasAtLeastOneUser")

    def test_IAMUserHasNoConsoleAccess(self):
        self.go("IAMUserHasNoConsoleAccess")

    def test_IAMUsersAreMembersAtLeastOneGroup(self):
        self.go("IAMUsersAreMembersAtLeastOneGroup")

    def test_IAMPolicyNotAllowFullIAMAccess(self):
        self.go("IAMPolicyNotAllowFullIAMAccess")

    def test_DataExplorerEncryptionUsesCustomKey(self):
        self.go("DataExplorerEncryptionUsesCustomKey")

    def test_MSQLenablesCustomerManagedKey(self):
        self.go("MSQLenablesCustomerManagedKey")

    def test_PGSQLenablesCustomerManagedKey(self):
        self.go("PGSQLenablesCustomerManagedKey")

    def test_StorageLoggingIsEnabledForBlobService(self):
        self.go("StorageLoggingIsEnabledForBlobService")

    def test_StorageLoggingIsEnabledForTableService(self):
        self.go("StorageLoggingIsEnabledForTableService")

    def test_SynapseLogMonitoringEnabledForSQLPool(self):
        self.go("SynapseLogMonitoringEnabledForSQLPool")
        
    def test_SynapseSQLPoolHasSecurityAlertPolicy(self):
        self.go("SynapseSQLPoolHasSecurityAlertPolicy")

    def test_SynapseSQLPoolHasVulnerabilityAssessment(self):
        self.go("SynapseSQLPoolHasVulnerabilityAssessment")

    def test_SynapseWorkspaceHasExtendedAuditLogs(self):
        self.go("SynapseWorkspaceHasExtendedAuditLogs")

    def test_VMHasBackUpMachine(self):
        self.go("VMHasBackUpMachine")

    def test_SubnetHasACL(self):
        self.go("SubnetHasACL")

    def test_GKEClustersAreNotUsingDefaultServiceAccount(self):
        self.go("GKEClustersAreNotUsingDefaultServiceAccount")

    def test_AzureMSSQLServerHasSecurityAlertPolicy(self):
        self.go("AzureMSSQLServerHasSecurityAlertPolicy")

    def test_AzureSynapseWorkspacesHaveNoIPFirewallRulesAttached(self):
        self.go("AzureSynapseWorkspacesHaveNoIPFirewallRulesAttached")

    def test_EncryptedEBSVolumeOnlyConnectedToEC2s(self):
        self.go("EncryptedEBSVolumeOnlyConnectedToEC2s")

    def test_ServiceAccountHasGCPmanagedKey(self):
        self.go("ServiceAccountHasGCPmanagedKey")

    def test_AutoScalingEnableOnDynamoDBTables(self):
        self.go("AutoScalingEnableOnDynamoDBTables")

    def test_EIPAllocatedToVPCAttachedEC2(self):
        self.go("EIPAllocatedToVPCAttachedEC2")

    def test_EFSAddedBackup(self):
        self.go("EFSAddedBackup")

    def test_EFSAddedBackupSuppress(self):
        self.go("EFSAddedBackupSuppress", "EFSAddedBackup")

    def test_Route53ARecordAttachedResource(self):
        self.go("Route53ARecordAttachedResource")

    def test_RouteTablePublicSubnetConnection(self):
        self.go("RouteTablePublicSubnetConnection")

    def test_PostgresRDSHasQueryLoggingEnabled(self):
        self.go("PostgresRDSHasQueryLoggingEnabled")

    def test_HTTPNotSendingPasswords(self):
        self.go("HTTPNotSendingPasswords")

    def test_PostgresDBHasQueryLoggingEnabled(self):
        self.go("PostgresDBHasQueryLoggingEnabled")

    def test_ALBProtectedByWAF(self):
        self.go("ALBProtectedByWAF")

    def test_APIProtectedByWAF(self):
        self.go("APIProtectedByWAF")

    def test_SQLServerAuditingEnabled(self):
        self.go("SQLServerAuditingEnabled")

    def test_WAF2HasLogs(self):
        self.go("WAF2HasLogs")

    def test_AppSyncProtectedByWAF(self):
        self.go("AppSyncProtectedByWAF")

    def test_SQLServerAuditingRetention90Days(self):
        self.go("SQLServerAuditingRetention90Days")

    def test_AWSSSMParameterShouldBeEncrypted(self):
        self.go("AWSSSMParametershouldbeEncrypted", "AWSSSMParameterShouldBeEncrypted")

    def test_AWSNATGatewaysshouldbeutilized(self):
        self.go("AWSNATGatewaysshouldbeutilized")

    def test_GCPKMSKeyRingsAreNotPubliclyAccessible(self):
        self.go("GCPKMSKeyRingsAreNotPubliclyAccessible")

    def test_GCPContainerRegistryReposAreNotPubliclyAccessible(self):
        self.go("GCPContainerRegistryReposAreNotPubliclyAccessible")

    def test_GCPDialogFlowAgentLoggingEnabled(self):
        self.go("GCPDialogFlowAgentLoggingEnabled")

    def test_GCPDialogFlowCxAgentLoggingEnabled(self):
        self.go("GCPDialogFlowCxAgentLoggingEnabled")

    def test_GCPDialogFlowCxWebhookLoggingEnabled(self):
        self.go("GCPDialogFlowCxWebhookLoggingEnabled")

    def test_GCPVertexAIPrivateEndpoint(self):
        self.go("GCPVertexAIPrivateEndpoint")

    def test_GCPVertexAIPrivateIndexEndpoint(self):
        self.go("GCPVertexAIPrivateIndexEndpoint")

    def test_GCPTpuV2VmPrivateEndpoint(self):
        self.go("GCPTpuV2VmPrivateEndpoint")

    def test_GCPVertexRuntimePrivate(self):
        self.go("GCPVertexRuntimePrivate")

    def test_GCPVertexRuntimeEncryptedWithCMK(self):
        self.go("GCPVertexRuntimeEncryptedWithCMK")

    def test_S3BucketVersioning(self):
        self.go("S3BucketVersioning")

    def test_S3PublicACLRead(self):
        self.go("S3PublicACLRead")

    def test_S3PublicACLWrite(self):
        self.go("S3PublicACLWrite")

    def test_S3BucketEncryption(self):
        self.go("S3BucketEncryption")

    def test_S3BucketLogging(self):
        self.go("S3BucketLogging")

    def test_AdministratorUserNotAssociatedWithAPIKey(self):
        self.go("AdministratorUserNotAssociatedWithAPIKey")

    def test_ApplicationGatewayEnablesWAF(self):
        self.go("ApplicationGatewayEnablesWAF")

    def test_S3KMSEncryptedByDefault(self):
        self.go("S3KMSEncryptedByDefault")

    def test_GCPNetworkDoesNotUseDefaultFirewall(self):
        self.go("GCPNetworkDoesNotUseDefaultFirewall")

    def test_S3BucketReplicationConfiguration(self):
        self.go("S3BucketReplicationConfiguration")

    def test_AppLoadBalancerTLS12(self):
        self.go("AppLoadBalancerTLS12")

    def test_GCPPostgreSQLDatabaseFlaglog_durationIsSetToON(self):
        self.go("GCPPostgreSQLDatabaseFlaglog_durationIsSetToON")

    def test_GCPPostgreSQLDatabaseFlaglog_executor_statsIsSetToOFF(self):
        self.go("GCPPostgreSQLDatabaseFlaglog_executor_statsIsSetToOFF")

    def test_GCPPostgreSQLDatabaseFlaglog_parser_statsIsSetToOFF(self):
        self.go("GCPPostgreSQLDatabaseFlaglog_parser_statsIsSetToOFF")

    def test_GCPPostgreSQLDatabaseFlaglog_planner_statsIsSetToOFF(self):
        self.go("GCPPostgreSQLDatabaseFlaglog_planner_statsIsSetToOFF")

    def test_GCPPostgreSQLDatabaseFlaglog_statement_statsIsSetToOFF(self):
        self.go("GCPPostgreSQLDatabaseFlaglog_statement_statsIsSetToOFF")

    def test_GCPComputeFirewallOverlyPermissiveToAllTraffic(self):
        self.go("GCPComputeFirewallOverlyPermissiveToAllTraffic")

    def test_AzureConfigMSSQLwithAD(self):
        self.go("AzureConfigMSSQLwithAD")

    def test_AzurePostgreSQLFlexServerNotOverlyPermissive(self):
        self.go("AzurePostgreSQLFlexServerNotOverlyPermissive")

    def test_GCPMySQLdbInstancePoint_In_TimeRecoveryBackupIsEnabled(self):
        self.go("GCPMySQLdbInstancePoint_In_TimeRecoveryBackupIsEnabled")

    def test_GCPdisableAlphaClusterFeatureInKubernetesEngineClusters(self):
        self.go("GCPdisableAlphaClusterFeatureInKubernetesEngineClusters")

    def test_AzureContainerInstanceconfigManagedIdentity(self):
            self.go("AzureContainerInstanceconfigManagedIdentity")

    def test_AzureAKSclusterAzureCNIEnabled(self):
        self.go("AzureAKSclusterAzureCNIEnabled")

    def test_AzureACR_HTTPSwebhook(self):
        self.go("AzureACR_HTTPSwebhook")

    def test_AzureSubnetConfigWithNSG(self):
        self.go("AzureSubnetConfigWithNSG")

    def test_AzureKeyVaultConfigPrivateEndpoint(self):
        self.go("AzureKeyVaultConfigPrivateEndpoint")

    def test_AzureStorageAccConfigWithPrivateEndpoint(self):
        self.go("AzureStorageAccConfigWithPrivateEndpoint")

    def test_OCI_K8EngineClusterBootVolConfigInTransitEncryption(self):
            self.go("OCI_K8EngineClusterBootVolConfigInTransitEncryption")

    def test_OCI_K8EngineClusterPodSecPolicyEnforced(self):
            self.go("OCI_K8EngineClusterPodSecPolicyEnforced")

    def test_OCI_KubernetesEngineClusterEndpointConfigWithNSG(self):
            self.go("OCI_KubernetesEngineClusterEndpointConfigWithNSG")

    def test_OCI_NFSaccessRestrictedToRootUsers(self):
            self.go("OCI_NFSaccessRestrictedToRootUsers")

    def test_OCI_NSGNotAllowRDP(self):
            self.go("OCI_NSGNotAllowRDP")

    def test_AzureSQLserverNotOverlyPermissive(self):
            self.go("AzureSQLserverNotOverlyPermissive")

    def test_AzureRecoveryServicesvaultConfigManagedIdentity(self):
            self.go("AzureRecoveryServicesvaultConfigManagedIdentity")

    def test_AzureAutomationAccConfigManagedIdentity(self):
            self.go("AzureAutomationAccConfigManagedIdentity")

    def test_AzureMariaDBserverUsingTLS_1_2(self):
            self.go("AzureMariaDBserverUsingTLS_1_2")
   
    def test_AzureMLWorkspaceWithPublicStorageAccount(self):
            self.go("AzureMLWorkspaceHBIPublicNetwork")

    def test_AzureMLWorkspacePublicNetwork(self):
            self.go("AzureMLWorkspacePublicNetwork")

    def test_AzureStorageAccountEnableSoftDelete(self):
            self.go("AzureStorageAccountEnableSoftDelete")

    def test_AWSdisableS3ACL(self):
        self.go("AWSdisableS3ACL")

    def test_AWS_private_MWAA_environment(self):
        self.go("AWS_private_MWAA_environment")

    def test_AzureStorageAccConfigSharedKeyAuth(self):
        self.go("AzureStorageAccConfigSharedKeyAuth")

    def test_AzureStorageAccConfig_SAS_expirePolicy(self):
        self.go("AzureStorageAccConfig_SAS_expirePolicy")

    def test_AzureVMconfigPublicIP_SerialConsoleAccess(self):
        self.go("AzureVMconfigPublicIP_SerialConsoleAccess")

    def test_AzurePostgreSQLserverConfigPrivEndpt(self):
        self.go("AzurePostgreSQLserverConfigPrivEndpt")

    def test_AzureMariaDBserverConfigPrivEndpt(self):
        self.go("AzureMariaDBserverConfigPrivEndpt")

    def test_AzureMySQLserverConfigPrivEndpt(self):
        self.go("AzureMySQLserverConfigPrivEndpt")

    def test_AzureMSSQLserverConfigPrivEndpt(self):
        self.go("AzureMSSQLserverConfigPrivEndpt")

    def test_AzureSynapseWorkspaceVAisEnabled(self):
        self.go("AzureSynapseWorkspaceVAisEnabled")

    def test_IBM_LoadBalancerforVPCisPrivate(self):
        self.go("IBM_LoadBalancerforVPCisPrivate")

    def test_IBM_VPCclassicAccessIsDisabled(self):
        self.go("IBM_VPCclassicAccessIsDisabled")

    def test_SageMakerIAMPolicyOverlyPermissiveToAllTraffic(self):
        self.go("SageMakerIAMPolicyOverlyPermissiveToAllTraffic")

    def test_IBM_RestrictServiceIDCreationInAccountSettings(self):
        self.go("IBM_RestrictServiceIDCreationInAccountSettings")

    def test_IBM_EnableMFAatAccountLevel(self):
        self.go("IBM_EnableMFAatAccountLevel")

    def test_IBM_RestrictAPIkeyCreationInAccountSettings(self):
        self.go("IBM_RestrictAPIkeyCreationInAccountSettings")

    def test_IBM_K8sClustersAccessibleViaPrivateEndPt(self):
        self.go("IBM_K8sClustersAccessibleViaPrivateEndPt")

    def test_RDSEncryptionInTransit(self):
        self.go("RDSEncryptionInTransit")

    def test_ACMWildcardDomainName(self):
        self.go("ACMWildcardDomainName")

    def test_CloudfrontOriginNotHTTPSOnly(self):
        self.go("CloudfrontOriginNotHTTPSOnly")

    def test_SQSEncryptionCMK(self):
        self.go("SQSEncryptionCMK")

    def test_LBTargetGroup(self):
        self.go("LBTargetGroup")

    def test_AzureSpringCloudTLSDisabled(self):
        self.go("AzureSpringCloudTLSDisabled")

    def test_GCPComputeRegionalForwardingRuleCheck(self):
        self.go("GCPComputeRegionalForwardingRuleCheck")

    def test_GCPComputeGlobalForwardingRuleCheck(self):
        self.go("GCPComputeGlobalForwardingRuleCheck")

    def test_AzureMySQLFlexibleServerConfigPrivEndpt(self):
        self.go("AzureMySQLFlexibleServerConfigPrivEndpt")

    def test_AzurePostgreSQLFlexibleServerConfigPrivEndpt(self):
        self.go("AzurePostgreSQLFlexibleServerConfigPrivEndpt")

    def test_OSSBucketPublic(self):
        self.go("OSSBucketPublic")

    def test_Route53ZoneHasMatchingQueryLog(self):
        self.go("Route53ZoneHasMatchingQueryLog")

    def test_ALBWebACLConfiguredWIthLog4jVulnerability(self):
        self.go("ALBWebACLConfiguredWIthLog4jVulnerability")

    def test_APIGatewayWebACLConfiguredWIthLog4jVulnerability(self):
        self.go("APIGatewayWebACLConfiguredWIthLog4jVulnerability")

    def test_AppsyncWebACLConfiguredWIthLog4jVulnerability(self):
        self.go("AppsyncWebACLConfiguredWIthLog4jVulnerability")

    def test_Route53ZoneEnableDNSSECSigning(self):
        self.go("Route53ZoneEnableDNSSECSigning")

    def test_LBWeakCiphers(self):
        self.go("LBWeakCiphers")

    def test_LambdaOpenCorsPolicy(self):
        self.go("LambdaOpenCorsPolicy")

    def test_registry_load(self):
        registry = Registry(parser=GraphCheckParser(), checks_dir=str(
            Path(__file__).parent.parent.parent.parent.parent / "checkov" / "terraform" / "checks" / "graph_checks"))
        registry.load_checks()
        self.assertGreater(len(registry.checks), 0)

    def go(self, dir_name: str, check_name: str | None = None) -> None:
        dir_path = os.path.join(os.path.dirname(os.path.realpath(__file__)),
                                f"resources/{dir_name}")
        check_name = dir_name if check_name is None else check_name
        assert os.path.exists(dir_path)
        policy_dir_path = os.path.dirname(checks.__file__)
        assert os.path.exists(policy_dir_path)
        found = False
        for root, d_names, f_names in os.walk(policy_dir_path):
            for f_name in f_names:
                if f_name == f"{check_name}.yaml":
                    found = True
                    policy = load_yaml_data(f_name, root)
                    assert policy is not None
                    expected = load_yaml_data("expected.yaml", dir_path)
                    assert expected is not None
                    report = get_policy_results(dir_path, [policy['metadata']['id']])

                    expected_to_fail = expected.get('fail', [])
                    expected_to_pass = expected.get('pass', [])
                    expected_to_skip = expected.get('skip', [])

                    self.assert_entities(expected_to_pass, report.passed_checks, True)
                    self.assert_entities(expected_to_fail, report.failed_checks, False)
                    self.assert_entities(expected_to_skip, report.skipped_checks, True)

        assert found

    def assert_entities(self, expected_entities: list[str], results: list[CheckResult], assertion: bool) -> None:
        self.assertEqual(len(expected_entities), len(results),
                         f"mismatch in number of results in {'passed' if assertion else 'failed'}, "
                         f"expected: {len(expected_entities)}, got: {len(results)}")
        for expected_entity in expected_entities:
            found = False
            for check_result in results:
                entity_id = check_result.resource
                if entity_id == expected_entity:
                    found = True
                    break
            self.assertTrue(found, f"expected to find entity {expected_entity}, {'passed' if assertion else 'failed'}")


def get_policy_results(root_folder: str, check_ids: list[str], external_registries=None):
    graph_runner = Runner()
    graph_runner.external_registries = external_registries if external_registries else []
    report = graph_runner.run(root_folder, runner_filter=RunnerFilter(checks=check_ids))
    return report


def wrap_policy(policy):
    policy['query'] = policy['definition']
    del policy['definition']


def load_yaml_data(source_file_name: str, dir_path: str) -> dict[str, Any] | None:
    expected_path = os.path.join(dir_path, source_file_name)
    if not os.path.exists(expected_path):
        return None

    with open(expected_path, "r") as f:
        expected_data = yaml.safe_load(f)

    return json.loads(json.dumps(expected_data))


def test_proxy_security_group_references(tmp_path: Path) -> None:
    module = tmp_path / "groups"
    module.mkdir()
    (module / "main.tf").write_text("""
resource "aws_security_group" "first" {}
resource "aws_security_group" "second" {}
resource "aws_security_group" "dependency" {}
output "ids" {
  value = [aws_security_group.first.id, aws_security_group.second.id]
  depends_on = [aws_security_group.dependency, aws_security_group.first]
}
""")
    template = """
module "groups" { source = "./groups" }
resource "aws_security_group" "local" {}
locals { sg_id = aws_security_group.local.id }
resource "aws_db_proxy" "example" {
  vpc_security_group_ids = concat(module.groups.ids, [local.sg_id])
  tags = { Groups = join(",", module.groups.ids), Group = local.sg_id }
}
"""
    main = tmp_path / "main.tf"
    main.write_text(template)
    attached = {"module.groups.aws_security_group.first", "module.groups.aws_security_group.second",
                "aws_security_group.local"}
    dependency = {"module.groups.aws_security_group.dependency"}
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    assert {record.resource for record in report.passed_checks} == attached
    assert {record.resource for record in report.failed_checks} == dependency

    main.write_text(template.replace("concat(module.groups.ids, [local.sg_id])", "[module.groups.ids[1]]"))
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    selected = {"module.groups.aws_security_group.second"}
    assert {record.resource for record in report.passed_checks} == selected
    assert {record.resource for record in report.failed_checks} == (attached - selected) | dependency

    main.write_text(template.replace("concat(module.groups.ids, [local.sg_id])", "var.unresolved_ids"))
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    assert not report.passed_checks
    assert {record.resource for record in report.failed_checks} == attached | dependency


@pytest.mark.parametrize("nested", [False, True])
@pytest.mark.parametrize(("expression", "selected"), [
    ("[module.a.ids[0], module.b.ids[1]]", {"a.first", "b.second"}),
    ("[module.a.ids[1], module.b.ids[0]]", {"a.second", "b.first"}),
    ("concat(module.a.ids, [module.b.ids[1]])", {"a.first", "a.second", "b.second"}),
    ("local.chosen", {"a.first", "b.second"}),
    ("var.enabled ? module.b.ids : module.a.ids", {"b.first", "b.second"}),
    ("[module.a.ids[1]]", {"a.second"}),
])
def test_proxy_security_group_module_instances(tmp_path: Path, nested: bool, expression: str, selected: set[str]) -> None:
    groups = tmp_path / "groups"
    groups.mkdir()
    (groups / "main.tf").write_text("""
resource "aws_security_group" "first" {}
resource "aws_security_group" "second" {}
resource "aws_security_group" "first_extra" {}
output "ids" {
  value = [aws_security_group.first.id, aws_security_group.second.id]
  depends_on = [aws_security_group.first_extra]
}
output "tag" { value = aws_security_group.first_extra.id }
""")
    if nested:
        wrapper = tmp_path / "wrapper"
        wrapper.mkdir()
        (wrapper / "main.tf").write_text("""
module "inner" { source = "../groups" }
output "ids" { value = module.inner.ids }
output "tag" { value = module.inner.tag }
""")
    source = "./wrapper" if nested else "./groups"
    (tmp_path / "main.tf").write_text(f"""
module "a" {{ source = "{source}" }}
module "b" {{ source = "{source}" }}
variable "enabled" {{ default = true }}
locals {{ chosen = [module.a.ids[0], module.b.ids[1]] }}
resource "aws_db_proxy" "example" {{
  vpc_security_group_ids = {expression}
  tags = {{ A = module.a.tag, B = module.b.tag, Other = module.b.ids[0] }}
}}
""")
    prefix = "module.inner." if nested else ""
    addresses = {
        f"{instance}.{name}": f"module.{instance}.{prefix}aws_security_group.{name}"
        for instance in ("a", "b") for name in ("first", "second", "first_extra")
    }
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    assert {record.resource for record in report.passed_checks} == {addresses[key] for key in selected}
    assert {record.resource for record in report.failed_checks} == {addresses[key] for key in addresses.keys() - selected}


@pytest.mark.parametrize(("instances", "left", "right"), [
    ("count = 2", "0", "1"),
    ('for_each = toset(["a", "b"])', '"a"', '"b"'),
])
def test_proxy_security_group_module_inputs(tmp_path: Path, instances: str, left: str, right: str) -> None:
    groups = tmp_path / "groups"
    groups.mkdir()
    (groups / "main.tf").write_text("""
resource "aws_security_group" "app" {}
resource "aws_security_group" "app_extra" {}
output "ids" { value = [aws_security_group.app.id, aws_security_group.app_extra.id] }
""")
    proxy = tmp_path / "proxy"
    proxy.mkdir()
    (proxy / "main.tf").write_text("""
variable "ids" { type = list(string) }
resource "aws_db_proxy" "example" { vpc_security_group_ids = var.ids }
""")
    (tmp_path / "main.tf").write_text(f"""
module "groups" {{
  source = "./groups"
  {instances}
}}
module "proxy" {{
  source = "./proxy"
  ids = [module.groups[{left}].ids[0], module.groups[{right}].ids[1]]
}}
""")
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    assert {record.resource for record in report.passed_checks} == {
        f"module.groups[{left}].aws_security_group.app", f"module.groups[{right}].aws_security_group.app_extra",
    }
    assert {record.resource for record in report.failed_checks} == {
        f"module.groups[{right}].aws_security_group.app", f"module.groups[{left}].aws_security_group.app_extra",
    }


def test_proxy_security_group_distinct_outputs(tmp_path: Path) -> None:
    # Distinct output names and paths give the renderer both edges. The rendered
    # list contains both local IDs, but each belongs to only one module call.
    for instance, output in (("a", "ids"), ("b", "other")):
        directory = tmp_path / instance
        directory.mkdir()
        (directory / "main.tf").write_text(f"""
resource "aws_security_group" "first" {{}}
resource "aws_security_group" "second" {{}}
output "{output}" {{ value = [aws_security_group.first.id, aws_security_group.second.id] }}
""")
    (tmp_path / "main.tf").write_text("""
module "a" { source = "./a" }
module "b" { source = "./b" }
resource "aws_db_proxy" "example" {
  vpc_security_group_ids = concat([module.a.ids[0]], [module.b.other[1]])
}
""")
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    assert {record.resource for record in report.passed_checks} == {
        "module.a.aws_security_group.first", "module.b.aws_security_group.second",
    }
    assert {record.resource for record in report.failed_checks} == {
        "module.a.aws_security_group.second", "module.b.aws_security_group.first",
    }


def test_proxy_security_group_conditional(tmp_path: Path) -> None:
    (tmp_path / "main.tf").write_text("""
resource "aws_security_group" "app" {}
resource "aws_security_group" "app_extra" {}
resource "aws_db_proxy" "example" {
  vpc_security_group_ids = true ? [aws_security_group.app_extra.id] : [aws_security_group.app.id]
  tags = { Name = aws_security_group.app.id }
}
""")
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    assert [record.resource for record in report.passed_checks] == ["aws_security_group.app_extra"]
    assert [record.resource for record in report.failed_checks] == ["aws_security_group.app"]


@pytest.mark.parametrize(("condition", "attached", "unused"), [
    ("true", "selected", "unused"),
    ("false", "unused", "selected"),
])
@pytest.mark.parametrize("mixed", [False, True])
def test_proxy_security_group_conditional_list_item(
    tmp_path: Path, condition: str, attached: str, unused: str, mixed: bool
) -> None:
    (tmp_path / "main.tf").write_text(f"""
resource "aws_security_group" "selected" {{}}
resource "aws_security_group" "unused" {{}}
{'resource "aws_security_group" "always" {}' if mixed else ''}
resource "aws_db_proxy" "example" {{
  vpc_security_group_ids = [
    {"aws_security_group.always.id," if mixed else ""}
    {condition} ? aws_security_group.selected.id : aws_security_group.unused.id
  ]
}}
""")
    report = get_policy_results(str(tmp_path), ["CKV2_AWS_5"])
    expected = {f"aws_security_group.{attached}"}
    if mixed:
        expected.add("aws_security_group.always")
    assert {record.resource for record in report.passed_checks} == expected
    assert {record.resource for record in report.failed_checks} == {f"aws_security_group.{unused}"}
