import os.path
import requests
from requests import utils
from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.logControl import ERROR
from idoc_api_test.tools.logDecorator import log_decorator
from idoc_api_test.tools.runtimeControl import runtime
from idoc_api_test.tools.yamlControl import YamlControl


class RequestControl:
    """
    二次封装requests
    """

    def http_request(self, method, data, **kwargs):
        """
        根据yaml文件读取的方法判断是否为规范的method
        :param method:
        :param data:
        :param kwargs:
        :return:
        """
        if method.upper() == "POST":
            return self.__do_request(data, data["method"], **kwargs)
        elif method.upper() == "GET":
            return self.__do_request(data, data["method"], **kwargs)
        elif method.upper() == "DELETE":
            return self.__do_request(data, data["method"], **kwargs)
        elif method.upper() == "PATCH":
            return self.__do_request(data, data["method"], **kwargs)
        elif method.upper() == "PUT":
            return self.__do_request(data, data["method"], **kwargs)
        else:
            raise TypeError(f"检查yaml文件method，错误")

    # runtime装饰器为时间监测器，如果接口执行时间超过3S，就报警
    @runtime(3000)
    # log_decorator为日志监控器，输出接口执行过程中的请求和返回内容，用于调试
    @log_decorator(True)
    def __do_request(self, data, method, **kwargs):
        """
        根据yaml文件的读取的数据进行具体的封装
        :param data:
        :param method:
        :param kwargs:
        :return:
        """
        __res = ""
        # 用下方定义的静态方法去处理数据中的url和data
        data["url"] = RequestControl.data_replace(data["url"])
        data["data"] = RequestControl.data_replace(data["data"])
        if isinstance(data, dict):
            if data["requestType"] == "json":
                __res = requests.request(method=method, url=data["url"], json=data["data"], headers=data["headers"],
                                         **kwargs)
            elif data["requestType"] == "file":
                __res = requests.request(method=method, url=data["url"], files=data["data"], headers=data["headers"],
                                         **kwargs)
            elif data["requestType"] == "params":
                __res = requests.request(method=method, url=data["url"], params=data["data"], headers=data["headers"],
                                         **kwargs)
            else:
                __res = requests.request(method=method, url=data["url"], data=data["data"], headers=data["headers"],
                                         **kwargs)
        if "signin" in data["url"]:
            origin_cookie = __res.cookies
            dict_cookie = requests.utils.dict_from_cookiejar(origin_cookie)
            if dict_cookie == {}:
                ERROR.logger.error("账号密码错误，未能正确生成cookie")
                return __res.json(), data
            else:
                return __res.json(), data, dict_cookie
        else:
            return __res.json(), data

    # 替换自定义的数据，通过递归的方式，根据不同的数据类型进行不同的处理，最后返回替换完成的数据
    @staticmethod
    def data_replace(data):
        cache_ob = YamlControl(ConfigHandler.cache_path).get_yaml_data()
        if data is not None:
            if isinstance(data, list):
                for i in data:
                    data[data.index(i)] = RequestControl.data_replace(i)
                return data
            elif isinstance(data, dict):
                for key in data:
                    data[key] = RequestControl.data_replace(data[key])
                return data
            elif isinstance(data, str):
                while "${" and "}" in data:
                    replace_value = data[data.find("${") + 2:data.find("}")]
                    new_value = cache_ob[replace_value]
                    replace_value_all = data[data.find("${"):data.find("}") + 1]
                    data = data.replace(replace_value_all, str(new_value))
            else:
                pass
            return data


if __name__ == "__main__":
    demo_path = os.path.join(ConfigHandler.data_path, "demo.yaml")
    path = YamlControl(demo_path)
    test_data = path.get_yaml_data()[0]
    print(test_data)
    res = RequestControl()
    response = res.http_request(test_data['method'], test_data)[2]
    print(response)

