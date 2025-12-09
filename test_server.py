import threading

from interfaces import ICommand

from server import ServerThread
from commands import StartServerCommand, HardStopCommand, SoftStopCommand


class CommandMock(ICommand):
    def __init__(self):
        self.count_called = 0

    def execute(self) -> None:
        self.count_called += 1


def get_server_thread() -> ServerThread:
    for thread in threading.enumerate():
        if isinstance(thread, ServerThread):
            return thread
    else:
        raise Exception('ServerThread not found')


def test_server_thread_start() -> None:
    """Тестирование запуска потока."""

    cmd = CommandMock()
    StartServerCommand([cmd]).execute()

    server_thread: ServerThread = get_server_thread()
    server_thread.stop()
    server_thread.join(timeout=0.5)

    assert isinstance(server_thread, ServerThread), 'Полученный поток должен быть типа ServerThread'


def test_event_synchronization() -> None:
    """Тестирование событий синхронизации."""

    cmd = CommandMock()
    StartServerCommand([cmd]).execute()

    server_thread: ServerThread = get_server_thread()

    server_thread.stop()
    server_thread.join(timeout=0.5)

    assert server_thread.started_event.is_set() == False, 'Событие должно быть равно False'


def test_server_with_command() -> None:
    """Тестирование запуска потока с тестовыми командами."""

    cmd = CommandMock()
    StartServerCommand([cmd, cmd]).execute()

    server_thread: ServerThread = get_server_thread()
    server_thread.stop()
    server_thread.join(timeout=0.5)

    result = cmd.count_called
    expected_result = 2

    assert result == expected_result, f'Ожидаемый результат: {expected_result}, полученный результат: {result}'


def test_server_with_hard_stop_command() -> None:
    """Тестирование запуска потока с командой HardStopCommand."""

    cmd = CommandMock()
    StartServerCommand([cmd, cmd, HardStopCommand(), cmd]).execute()

    result = cmd.count_called
    expected_result = 2

    assert result == expected_result, f'Ожидаемый результат: {expected_result}, полученный результат: {result}'


def test_server_with_soft_stop_command() -> None:
    """Тестирование запуска потока с командой SoftStopCommand."""

    cmd = CommandMock()
    StartServerCommand([cmd, cmd, SoftStopCommand(), cmd]).execute()

    result = cmd.count_called
    expected_result = 3

    assert result == expected_result, f'Ожидаемый результат: {expected_result}, полученный результат: {result}'
