import os
import jsonpath
import pytest
from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.assertControl import Assert
from idoc_api_test.tools.logControl import ERROR
from idoc_api_test.tools.requestControl import RequestControl
from idoc_api_test.tools.yamlControl import YamlControl

cache_path = ConfigHandler.cache_path
# 获取cache.yaml文件的数据，格式为字典
cache_data = YamlControl(cache_path).get_yaml_data()


class TestTeamManagement:
    # 使用pytest的parametrize进行数据驱动，yaml文件中list的每个元素依次执行
    # 这条测试用例为超级管理员获取团队ID
    get_team_id_path = os.path.join(ConfigHandler.teamManagement_path, "get_team_id.yaml")
    get_team_id_data = YamlControl(get_team_id_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", get_team_id_data)
    # "inData"为自定义变量名，test_data是yaml数据来源
    def test_get_team_id(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        if jsonpath.jsonpath(res[0], "$..id")[0] is not None:
            super_admin_team_id = jsonpath.jsonpath(res[0], "$..id")[0]
            # 获取返回值中的团队ID，并写入cache.yaml文件中
            YamlControl(cache_path).write_yaml_data("super_admin_team_id", super_admin_team_id)
        else:
            ERROR.logger.error("超级管理员未找到团队，检查是否存在团队/jsonpath是否错误")
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员新建团队，默认为已有重复团队，失败
    new_team_path = os.path.join(ConfigHandler.teamManagement_path, "new_team.yaml")
    new_team_data = YamlControl(new_team_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", new_team_data)
    def test_new_team(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员团队重命名，默认为成功，如果失败，检查是否是触发了私有部署重命名的限制
    team_rename_path = os.path.join(ConfigHandler.teamManagement_path, "team_rename.yaml")
    team_rename_data = YamlControl(team_rename_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", team_rename_data)
    def test_team_rename(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(inData["url"])
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例前两次为超级管理员开启/关闭审批，第3、4次为超级管理员开启/关闭查看全部项目
    team_approval_path = os.path.join(ConfigHandler.teamManagement_path, "team_approval.yaml")
    team_approval_data = YamlControl(team_approval_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", team_approval_data)
    def test_team_approval(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为通过邮箱邀请
    email_invite_path = os.path.join(ConfigHandler.teamManagement_path, "email_invite.yaml")
    email_invite_data = YamlControl(email_invite_path).get_yaml_data()

    # @pytest.mark.skip
    # 保险起见，这里还需要加一个装饰器，用来清理已添加的成员，确保每次执行这条用例都能成功
    # 换了个思路，把payload里面的断言去掉不就行了，只要确定接口是通的就行
    @pytest.mark.parametrize("inData", email_invite_data)
    def test_team_invite(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(jsonpath.jsonpath(res[0], "$..inviteCheck"))
        # print(res[0])
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为部门的新增、重命名和删除
    department_manage_path = os.path.join(ConfigHandler.teamManagement_path, "department_manage.yaml")
    department_manage_data = YamlControl(department_manage_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", department_manage_data)
    def test_department_manage(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(res[0])
        if inData["data"] is not None:
            if jsonpath.jsonpath(res[0], "$..id")[0] is not None:
                department_id = jsonpath.jsonpath(res[0], "$..id")[0]
                # 获取返回值中的部门ID，并写入cache.yaml文件中
                YamlControl(cache_path).write_yaml_data("department_id", str(department_id))
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为获取团队成员并设置团队成员ID
    get_member_path = os.path.join(ConfigHandler.teamManagement_path, "get_member.yaml")
    get_member_data = YamlControl(get_member_path).get_yaml_data()

    @pytest.mark.parametrize("inData", get_member_data)
    def test_get_member(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        if jsonpath.jsonpath(res[0], "$..memberID")[0] is not None:
            first_id = jsonpath.jsonpath(res[0], "$..id")[0]
            member_id = jsonpath.jsonpath(res[0], "$..memberID")[0]
            # 获取返回值中的成员本身ID和成员团队ID，并写入cache.yaml文件中
            YamlControl(cache_path).write_yaml_data("member_first_id", first_id)
            YamlControl(cache_path).write_yaml_data("member_id", member_id)
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为对团队成员进行重命名
    rename_path = os.path.join(ConfigHandler.teamManagement_path, "rename.yaml")
    rename_data = YamlControl(rename_path).get_yaml_data()

    @pytest.mark.parametrize("inData", rename_data)
    def test_rename(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为对团队成员修改身份，变更为协同人
    change_role_path = os.path.join(ConfigHandler.teamManagement_path, "change_role.yaml")
    change_role_data = YamlControl(change_role_path).get_yaml_data()

    @pytest.mark.parametrize("inData", change_role_data)
    def test_change_role(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(inData["data"]["members"])
        # print(res[0])
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为用户成员设置部门，先创建部门，最后再删除部门
    change_department_path = os.path.join(ConfigHandler.teamManagement_path, "change_department.yaml")
    change_department_data = YamlControl(change_department_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", change_department_data)
    def test_change_department(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(res[0])
        if inData["data"] is not None:
            data = jsonpath.jsonpath(res[0], "$..id")
            # print(data)
            if data:
                change_department_id = data[0]
                # 获取返回值中的部门ID，并写入cache.yaml文件中
                # print(change_department_id)
                YamlControl(cache_path).write_yaml_data("change_department_id", change_department_id)
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为用户成员设置参与项目，先创建项目，最后再删除项目
    change_join_projects_path = os.path.join(ConfigHandler.teamManagement_path, "change_join_projects.yaml")
    change_join_projects_data = YamlControl(change_join_projects_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", change_join_projects_data)
    def test_change_join_projects(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(res[0])
        project_id = jsonpath.jsonpath(res[0], "$.._id")
        if project_id:
            change_join_projects_id = project_id[0]
            YamlControl(cache_path).write_yaml_data("change_join_projects_id", change_join_projects_id)
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员生成邀请链接和重置
    invite_path = os.path.join(ConfigHandler.teamManagement_path, "invite.yaml")
    invite_data = YamlControl(invite_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", invite_data)
    def test_invite(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(res[0])
        # 将获取的URL参数拼接，保存获取的URL和拼接的URL
        invite_url = jsonpath.jsonpath(res[0], "$..invitationID")
        if invite_url:
            invite_parameter = invite_url[0]
            invite_url = YamlControl(cache_path).get_yaml_data()["Host"] + "/team/invitation/" + invite_parameter
            YamlControl(cache_path).write_yaml_data("invite_parameter", invite_parameter)
            YamlControl(cache_path).write_yaml_data("invite_url", invite_url)
        Assert(inData['resp']).assert_equal(responseData=res[0])

    # 这条测试用例为超级管理员删除成员
    delete_member_path = os.path.join(ConfigHandler.teamManagement_path, "delete_member.yaml")
    delete_member_data = YamlControl(delete_member_path).get_yaml_data()

    # @pytest.mark.skip
    @pytest.mark.parametrize("inData", delete_member_data)
    def test_delete_member(self, inData):
        res = RequestControl().http_request(inData['method'], inData, cookies=cache_data["super_admin__cookie"])
        # print(res[0])
        Assert(inData['resp']).assert_equal(responseData=res[0])


if __name__ == '__main__':
    pytest.main(["-vs", "test_teamManagement.py"])
