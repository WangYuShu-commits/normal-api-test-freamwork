import os

import jsonpath

from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.test_case.cc_platform.test_teamManagement import cache_data, cache_path
from idoc_api_test.tools.assertControl import Assert
from idoc_api_test.tools.logControl import ERROR
from idoc_api_test.tools.requestControl import RequestControl
from idoc_api_test.tools.yamlControl import YamlControl


# 简化请求方式，添加默认cookie
def data_demo(inData):
    res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
    return res


# 通过key获取对应的值，将其保存在cache中
def set_cache(data, key, name):
    if type(key) != str or type(name) != str:
        print("key或name的数据类型错误，请检查后重试")
        return
    # 将传入的key值添加jsonpath全局搜索语法
    key = "$.." + key
    if jsonpath.jsonpath(data, key)[0] is not None:
        jsonpath_value = jsonpath.jsonpath(data, key)[0]
        YamlControl(cache_path).write_yaml_data(name, jsonpath_value)
    else:
        ERROR.logger.error("未能正确设置全局变量，请检查key:{}和name:{}是否正确".format(key, name))


def get_yaml_data(ConfigHandler_path, yaml_name):
    file_data = ""
    # 需要调用对应的类属性，在这里添加判断
    if ConfigHandler_path == "projectManagement_path":
        file_path = os.path.join(ConfigHandler.projectManagement_path, yaml_name)
        file_data = YamlControl(file_path).get_yaml_data()
    return file_data
