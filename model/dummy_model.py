class DummyModel:
    """더미 데이터/로직. 콘솔 입출력 없음."""

    def __init__(self):
        self._count = 0

    def greet(self, name):
        return f"Hello, {name}!"

    def increment_and_get(self):
        self._count += 1
        return self._count
