import traceback


class BaseError(Exception):
    def __init__(
        self, msg: str = "Terjadi kesalahan Pada Aplikasi", code: str | None = None
    ):
        self.msg = msg
        self.code = code
        super().__init__(self.msg)

    def __str__(self) -> str:
        trace_back = traceback.extract_tb(self.__traceback__)
        prefix = f"[{self.code}] " if self.code else ""

        if not trace_back:
            return f"{prefix}{self.msg}"

        locations = [
            f'  File "{tb.filename}", line {tb.lineno}, in {tb.name}'
            for tb in trace_back
        ]
        formatted_loc = "\n".join(locations)
        return f"{prefix}{self.msg}\n{formatted_loc}"


class ValidationError(BaseError):
    pass


class ErrPermision(BaseError):
    pass


class ErrOs(BaseError):
    pass


class ErrValue(BaseError):
    pass


class NotFoundErr(BaseError):
    pass


class ErrCodec(BaseError):
    pass
