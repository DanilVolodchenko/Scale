from queue import Queue, Empty

from interfaces import ICommand
from server import ServerThread
from handlers import ExceptionHandler


def default_thread_behavior(queue: Queue[ICommand]) -> None:
    try:
        cmd = queue.get(timeout=0.3)
    except Empty:
        return

    try:
        cmd.execute()
    except Exception as exc:
        ExceptionHandler.handler(type(exc)).handle(cmd, exc)


def soft_stop_behavior(queue: Queue[ICommand]) -> None:
    try:
        cmd = queue.get(timeout=0.3)
    except Empty:
        thread = ServerThread.get_current_instance()
        thread.stop()
    else:
        try:
            cmd.execute()
        except Exception as exc:
            print(f'({exc.__class__.__name__}) {exc}')
