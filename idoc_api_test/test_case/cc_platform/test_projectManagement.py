import pytest
from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.assertControl import Assert
from idoc_api_test.tools.simpleMethod import data_demo, set_cache, get_yaml_data
from idoc_api_test.tools.yamlControl import YamlControl

cache_path = ConfigHandler.cache_path
# 获取cache.yaml文件的数据，格式为字典
cache_data = YamlControl(cache_path).get_yaml_data()


class TestProjectManagement:
    # 这条测试用例为超级管理员新建项目
    new_project_data = get_yaml_data("projectManagement_path", "new_project.yaml")

    @pytest.mark.parametrize("inData", new_project_data)
    def test_new_project(self, inData):
        res = data_demo(inData)
        set_cache(res[0], "_id", "project_id")
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员新建项目集
    new_appset_data = get_yaml_data("projectManagement_path", "new_appset.yaml")

    @pytest.mark.parametrize("inData", new_appset_data)
    def test_new_appset(self, inData):
        res = data_demo(inData)
        set_cache(res[0], "_id", "appset_id")
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员新建分组
    new_tag_data = get_yaml_data("projectManagement_path", "new_tag.yaml")

    @pytest.mark.parametrize("inData", new_tag_data)
    def test_new_tag(self, inData):
        res = data_demo(inData)
        set_cache(res[0], "_id", "tag_id")
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员查看所有项目和项目集
    all_app_data = get_yaml_data("projectManagement_path", "all_app.yaml")

    @pytest.mark.parametrize("inData", all_app_data)
    def test_new_tag(self, inData):
        res = data_demo(inData)
        Assert(inData['resp']).assert_equal(responseData=res[0])
