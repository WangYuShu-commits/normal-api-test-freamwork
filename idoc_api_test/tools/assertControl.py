import jsonpath
from idoc_api_test.tools.logControl import INFO, ERROR, WARNING


class Assert:
    def __init__(self, assertData: dict):
        self.assertData = assertData

    def assert_equal(self, responseData: dict):
        # 进行一次数据检查，确保responseData为字典类型
        self.__check_params(responseData)
        # 循环获取resp中的断言，此方法用于获取断言必要的数据
        for key in self.assertData:
            # 获取yaml文件中的期望value值
            assert_value = self.assertData[key]["value"]
            # 获取yaml文件中的断言的jsonpath的数据
            assert_jsonpath = self.assertData[key]["jsonpath"]
            # 获取yaml文件中的断言方式
            assert_type = self.assertData[key]["type"]
            # 根据yaml文件中读取的jsonpath，获取对象的接口响应数据
            respData = jsonpath.jsonpath(responseData, assert_jsonpath)

            if respData:
                self.assert_type(respData[0], assert_type, assert_value)
            else:
                ERROR.logger.error("jsonpath获取值失败{}".format(assert_jsonpath))
                raise

    @staticmethod
    def assert_type(key: any, type: str, value: any):
        # 根据assert_jsonpath方法传递过来的值进行断言
        try:
            if type == "==":
                assert key == value
            elif type == "!=":
                assert key != value
            elif type.lower() == "in":
                assert key in value
            elif type.lower() == "not in":
                assert key not in value
            else:
                raise f"断言失败，不支持{type}类型断言，检查断言类型"
        except AssertionError:
            ERROR.logger.error("断言失败，预期值：{}，断言类型{}，实际值：{}".format(value, type, key))
            raise

    @staticmethod
    def __check_params(responseData):
        if isinstance(responseData, dict):
            pass
        else:
            raise "responseData的数据类型必须要是字典类型"
