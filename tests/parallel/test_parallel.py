import multiprocessing
import os
import unittest
from unittest.mock import patch

from checkov.common.models.enums import ParallelizationType
from checkov.common.parallelizer.parallel_runner import ParallelRunner

class TestParallel(unittest.TestCase):
    # Windows os tests
    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_default_for_windows(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Windows'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.THREAD)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0', 'CHECKOV_PARALLELIZATION_TYPE': 'none'})
    def test_windows_with_override_to_none(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Windows'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.NONE)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0', 'CHECKOV_PARALLELIZATION_TYPE': 'fork'})
    def test_windows_with_override_to_fork(self) -> None:
        # fork and spawn is not supporting by Windows
        with unittest.mock.patch('platform.system', return_value='Windows'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.FORK)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_windows_with_explicitly_to_spawn(self) -> None:
        # fork and spawn is not supporting by Windows
        with unittest.mock.patch('platform.system', return_value='Windows'):
            parallel_runner = ParallelRunner(parallelization_type=ParallelizationType.SPAWN)
            self.assertEqual(parallel_runner.type, ParallelizationType.THREAD)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_windows_with_explicitly_to_none(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Darwin'):
            parallel_runner = ParallelRunner(parallelization_type=ParallelizationType.NONE)
            self.assertEqual(parallel_runner.type, ParallelizationType.NONE)

    # macOS os tests
    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_mac_default(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Darwin'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.THREAD)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0', 'CHECKOV_PARALLELIZATION_TYPE': 'none'})
    def test_mac_with_override_to_none(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Darwin'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.NONE)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0', 'CHECKOV_PARALLELIZATION_TYPE': 'fork'})
    def test_mac_with_override_to_fork(self) -> None:
        # fork and spawn is not supporting by macOS
        with unittest.mock.patch('platform.system', return_value='Darwin'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.FORK)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_mac_with_explicitly_to_spawn(self) -> None:
        # fork and spawn is not supporting by macOS
        with unittest.mock.patch('platform.system', return_value='Darwin'):
            parallel_runner = ParallelRunner(parallelization_type=ParallelizationType.SPAWN)
            self.assertEqual(parallel_runner.type, ParallelizationType.THREAD)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_mac_with_explicitly_to_none(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Darwin'):
            parallel_runner = ParallelRunner(parallelization_type=ParallelizationType.NONE)
            self.assertEqual(parallel_runner.type, ParallelizationType.NONE)

    # general tests
    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_default_linux(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Linux'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.FORK)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0', 'CHECKOV_PARALLELIZATION_TYPE': 'spawn'})
    def test_linux_override_by_env_param(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Linux'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.SPAWN)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_linux_override_by_incoming_param(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Linux'):
            parallel_runner = ParallelRunner(parallelization_type=ParallelizationType.SPAWN)
            self.assertEqual(parallel_runner.type, ParallelizationType.SPAWN)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '1'})
    def test_linux_running_by_pycharm(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Linux'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.NONE)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '1', 'CHECKOV_PARALLELIZATION_TYPE': 'spawn'})
    def test_linux_running_by_pycharm_override_by_env_param(self) -> None:
        with unittest.mock.patch('platform.system', return_value='Linux'):
            parallel_runner = ParallelRunner()
            self.assertEqual(parallel_runner.type, ParallelizationType.SPAWN)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_fork_worker_killed_does_not_deadlock(self) -> None:
        import platform as pf
        if pf.system() == "Windows":
            return
        runner = ParallelRunner(workers_number=2, parallelization_type=ParallelizationType.FORK)
        runner.type = ParallelizationType.FORK

        def worker_task(x: int) -> int:
            if x == 1:
                import signal
                os.kill(os.getpid(), signal.SIGKILL)
            return x * 10

        results = list(runner.run_function(worker_task, [1, 2, 3, 4], group_size=2))
        self.assertEqual(results, [30, 40])

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_fork_worker_exception_does_not_deadlock(self) -> None:
        import platform as pf
        if pf.system() == "Windows":
            return
        runner = ParallelRunner(workers_number=2, parallelization_type=ParallelizationType.FORK)
        runner.type = ParallelizationType.FORK

        def worker_task(x: int) -> bytes:
            if x == 1:
                raise ValueError("worker failed")
            # larger than a pipe buffer, so the worker blocks in send() until the parent reads it
            return b"x" * 1024 * 1024

        children_before = multiprocessing.active_children()
        with self.assertRaises(ValueError):
            list(runner.run_function(worker_task, [1, 2, 3, 4], group_size=2))

        # the parent stops at the error of item 1, while the results of items 2, 3 and 4 are still to come
        self.assert_workers_end(children_before)

    @patch.dict(os.environ, {'PYCHARM_HOSTED': '0'})
    def test_fork_unfinished_iteration_does_not_deadlock(self) -> None:
        import platform as pf
        if pf.system() == "Windows":
            return
        runner = ParallelRunner(workers_number=2, parallelization_type=ParallelizationType.FORK)
        runner.type = ParallelizationType.FORK

        def worker_task(x: int) -> bytes:
            # larger than a pipe buffer, so the worker blocks in send() until the parent reads it
            return b"x" * 1024 * 1024

        children_before = multiprocessing.active_children()
        results = runner.run_function(worker_task, [1, 2, 3, 4], group_size=2)
        next(results)
        results.close()

        # only one of the four results was read
        self.assert_workers_end(children_before)

    def assert_workers_end(self, children_before: list) -> None:
        workers = [child for child in multiprocessing.active_children() if child not in children_before]
        try:
            for worker in workers:
                worker.join(timeout=10)
            self.assertEqual([worker.name for worker in workers if worker.is_alive()], [])
        finally:
            for worker in workers:
                if worker.is_alive():
                    worker.kill()
                    worker.join()

if __name__ == "__main__":
    unittest.main()
