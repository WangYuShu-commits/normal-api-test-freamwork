import time

from idoc_api_test.tools.logControl import ERROR


def runtime(number: int):
    """
    封装一个执行时间装饰器，用于监测接口执行时间
    :param number:
    :return:
    """
    if isinstance(number, int):
        def decorator(func):
            def swapper(*args, **kwargs):
                start_time = int(time.time() * 1000)
                res = func(*args, **kwargs)
                end_time = int(time.time() * 1000)
                run_time = end_time - start_time
                if run_time > number:
                    ERROR.logger.error(
                        "\n=================================================================================\n"
                        "测试用例执行时间超出预设值.\n"
                        "接口运行时间:{0} ms\n"
                        "================================================================================="
                        .format(run_time)
                    )
                return res

            return swapper

        return decorator
    else:
        raise TypeError("参数类型错误")
