import os
import time

import pytest

from config.setting import ConfigHandler
from tools.feishuNotice import FeishuNotice
from tools.logControl import INFO, ERROR
from tools.yamlControl import YamlControl


def run():
    project_name = YamlControl(ConfigHandler.config_path).get_yaml_data()['ProjectName']
    try:
        INFO.logger.info(
            """
            开始执行{}项目，当前时间为{}
            """.format(project_name, time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))
        )
        pytest.main()
        os.system("allure generate ./temp -o ./report --clean")
        # 下面是飞书机器人，需要的时候开启就行
        # FeishuNotice().push_report()
    except BaseException as e:
        ERROR.logger.error(e.args)
        raise


if __name__ == "__main__":
    run()
