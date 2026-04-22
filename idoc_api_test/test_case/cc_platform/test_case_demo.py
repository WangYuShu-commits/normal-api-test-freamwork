import os
import pytest

from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.assertControl import Assert
from idoc_api_test.tools.requestControl import RequestControl
from idoc_api_test.tools.yamlControl import YamlControl

demo_path = os.path.join(ConfigHandler.data_path, "demo.yaml")
path = YamlControl(demo_path)
test_data = path.get_yaml_data()

# 先注释了，需要的时候再打开
class Test:

    # 使用pytest的parametrize进行数据驱动，yaml文件中list的每个元素依次执行
    @pytest.mark.parametrize("inData", test_data)
    # "inData"为自定义变量名，test_data是yaml数据来源
    def test_demo(self, inData):
        res = RequestControl().http_request(inData['method'], inData)
        # response = res[0]
        # print(response)
        # print(inData['resp'],type(inData['resp']))
        # 断言，inData['resp']为预期结果，responseData=res[0]为响应的实际结果
        Assert(inData['resp']).assert_equal(responseData=res[0])

if __name__ == '__main__':

    pytest.main(["-vs", "test_case_demo.py"])
