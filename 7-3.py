def randrange(self, start, stop=None, step=_ONE):
    “””range(stop) 또는 range(start, stop[, step])에서 임의의 항목을 선택한다

    choice(range(start, stop, step))와 거의 같지만
    임의로 큰 범위를 지원하며 일반적인 경우에 최적화되어 있다

    """

    # 이 코드는 일반적인 경우에 빠르게 동작하도록 하면서
    # 적절한 오류 검사를 수행하기 위해 다소 복잡하게 작성되었다
    istart = _index(start)
    if stop is None:
        # “step != 1”을 확인하지 않는 이유는
        # 아직 타입 검사가 수행되지 않았고 정수로 변환되지 않았기 때문이다
        if step is not _ONE:
            raise TypeError("Missing a non-None stop argument")
        if istart > 0:
            return self._randbelow(istart)
        raise ValueError("empty range for randrange()")

    # Stop인수가 제공됨.
    istop = _index(stop)
    width = istop - istart
    istep = _index(step)
    # 빠른 경로
    if istep == 1:
        if width > 0:
            return istart + self._randbelow(width)
        raise ValueError(f"empty range in randrange({start}, {stop})")

    # 미지원 step 인수가 제공됨
    if istep > 0:
        n = (width + istep - 1) // istep
    elif istep < 0:
        n = (width + istep + 1) // istep
    else:
        raise ValueError("zero step for randrange()")
    if n <= 0:
        raise ValueError(f"empty range in randrange({start}, {stop}, {step})")
    return istart + istep * self._randbelow(n)
