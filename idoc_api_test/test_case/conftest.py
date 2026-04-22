import os

import pytest

from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.logControl import ERROR, INFO
from idoc_api_test.tools.requestControl import RequestControl
from idoc_api_test.tools.yamlControl import YamlControl

config_ob = YamlControl(ConfigHandler.config_path)
cache_ob = YamlControl(ConfigHandler.cache_path)

"""
所有的初始化都必须加前缀，a/b/c
conftest文件执行时不是从上到下的，是按照首字母来执行的，如果不加前缀改变执行顺序，关联接口就会报错
a 用于初始化环境
b 用于初始化第一步的全局变量
c 用于初始化依赖于第一步的全局变量
"""


# 初始化清理temp报告
@pytest.fixture(scope="session", autouse=True)
def a_clear_report():
    try:
        for i in os.listdir(ConfigHandler.temp_path):
            if i.find("json") > 0:
                file_path = os.path.join(ConfigHandler.temp_path, i)
                os.remove(file_path)
        for i in os.listdir(ConfigHandler.platform_temp_path):
            if i.find("json") > 0:
                file_path = os.path.join(ConfigHandler.platform_temp_path, i)
                os.remove(file_path)
    except BaseException as e:
        ERROR.logger.error("未能正常清理temp报告")
        ERROR.logger.error(e.args)


# 初始化host
@pytest.fixture(scope="session", autouse=True)
def a_set_host():
    try:
        host_value = config_ob.get_yaml_data()["Host"]
        cache_ob.write_yaml_data("Host", host_value)
    except BaseException as e:
        ERROR.logger.error("host未能正常初始化")
        ERROR.logger.error(e.args)


# 初始化super_admin的账号
@pytest.fixture(scope="session", autouse=True)
def a_set_super_admin():
    try:
        super_admin_value = config_ob.get_yaml_data()["super_admin"]
        cache_ob.write_yaml_data("super_admin", super_admin_value)
    except BaseException as e:
        ERROR.logger.error("super_admin未能正常初始化")
        ERROR.logger.error(e.args)


# 初始化member的账号
@pytest.fixture(scope="session", autouse=True)
def a_set_member():
    try:
        member_value = config_ob.get_yaml_data()["member"]
        cache_ob.write_yaml_data("member", member_value)
    except BaseException as e:
        ERROR.logger.error("member未能正常初始化")
        ERROR.logger.error(e.args)


"""
下面的代码用于初始化获取cookie
注意：需要先手动注册这两个账号，并保证这两个账号都只有一个初始团队，超级管理员都是自己
如果需要省略上面的步骤，需要再加一个前置，用于在数据库中清理已有的账号和重新注册账号
但是这前置需要的时间多一些，先把主体写了再来补这里，目前暂列二期计划
其实数据库的操作也需要，涉及到了不同版本和身份的操作，现在先写免费版本的操作和判断
"""
set_up_signin_path = os.path.join(ConfigHandler.data_path, "set_up_signin.yaml")
signin_data = YamlControl(set_up_signin_path).get_yaml_data()


# 初始化super_admin的cookie
@pytest.fixture(scope="session", autouse=True)
def b_admin_cookie_get():
    try:
        admin_signin_data = signin_data[0]
        res = RequestControl().http_request(admin_signin_data['method'], admin_signin_data)
        if admin_signin_data["detail"].find("超级管理员") > 0:
            cache_ob.write_yaml_data("super_admin__cookie", res[2])
    except BaseException as e:
        ERROR.logger.error("超级管理员的cookie未能正常初始化")
        ERROR.logger.error(e.args)


# 初始化member的cookie
@pytest.fixture(scope="session")
def b_member_cookie_get():
    try:
        member_signin_data = signin_data[1]
        res = RequestControl().http_request(member_signin_data['method'], member_signin_data)
        if member_signin_data["detail"].find("成员") > 0:
            cache_ob.write_yaml_data("member__cookie", res[2])
    except BaseException as e:
        ERROR.logger.error("成员的cookie未能正常初始化")
        ERROR.logger.error(e.args)


if __name__ == "__main__":
    # pass
    a_clear_report()
