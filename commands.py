from queue import Queue

from interfaces import ICommand
from server import ServerThread
from constants import Behavior
from behaviors import default_thread_behavior, soft_stop_behavior


class StartServerCommand(ICommand):
    def __init__(self, commands: list[ICommand], behavior: Behavior = default_thread_behavior) -> None:
        self._commands = commands
        self._behavior = behavior

    def execute(self) -> None:
        queue = Queue()

        for command in self._commands:
            queue.put(command)

        thread = ServerThread(queue, self._behavior)
        thread.start()


class HardStopCommand(ICommand):

    def execute(self) -> None:
        thread = ServerThread.get_current_instance()
        thread.stop()


class SoftStopCommand(ICommand):

    def execute(self) -> None:
        thread = ServerThread.get_current_instance()
        thread.behavior = soft_stop_behavior
