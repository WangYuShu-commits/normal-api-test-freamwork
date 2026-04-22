from idoc_api_test.tools.logControl import INFO


def log_decorator(switch: bool):
    """
    封装一个日志装饰器，用于打印请求发送时的信息
    :param switch:
    :return:
    """
    if isinstance(switch, bool):
        def decorator(func):
            def swapper(*args, **kwargs):
                res = func(*args, **kwargs)
                if switch:
                    if res is not None:
                        INFO.logger.info(
                            f"\n=================================================================================\n"
                            f"接口标题: {res[1]['detail']}\n"
                            f"请求路径: {res[1]['url']}\n"
                            f"请求方法: {res[1]['method']}\n"
                            f"请求头:   {res[1]['headers']}\n"
                            f"请求内容: {res[1]['data']}\n"
                            f"接口响应内容: {res[0]}\n"
                            "================================================================================="
                        )
                    return res
                else:
                    return res

            return swapper

        return decorator
    else:
        raise TypeError("日志开关只能为Ture或False")
