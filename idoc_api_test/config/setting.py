import os
import platform


def get_system():
    # 获取当前操作系统
    now_system = platform.system()
    return now_system


class ConfigHandler:
    separator = "\\"
    # 判断当前执行系统，默认为Windows
    if get_system() == "Linux" or get_system() == "Darwin":
        separator = "/"

    # 理论上最好加上分隔符，但是os.path.join（）方法会自动添加分隔符，看Linux和Mac能不能正常运行再修改
    # 项目路径
    root_path = os.path.abspath(__file__).split("config")[0]
    # 配置文件路径
    config_path = os.path.join(root_path, "config", "config.yaml")
    # 临时文件cache路径
    cache_path = os.path.join(root_path, "config", "cache.yaml")
    # data路径
    data_path = os.path.join(root_path, "data")
    # teamManagement路径
    teamManagement_path = os.path.join(data_path, "cc_platform", "teamManagement")
    # ProjectManagement路径
    projectManagement_path = os.path.join(data_path, "cc_platform", "projectManagement")
    # 文件file路径
    file_path = os.path.join(root_path, "file")
    # 日志路径
    log_path = os.path.join(root_path, "logs")
    info_log_path = os.path.join(root_path, "logs", "info.log")
    warning_log_path = os.path.join(root_path, "logs", "warning.log")
    error_log_path = os.path.join(root_path, "logs", "error.log")
    # 报告路径
    report_path = os.path.join(root_path, "report")
    # test_case路径
    test_case_path = os.path.join(root_path, "test_case")
    # tools路径
    tools_path = os.path.join(root_path, "tools")
    # temp路径
    temp_path = os.path.join(root_path, "temp")
    # test_case路径下的cc_platform路径
    platform_temp_path = os.path.join(root_path, "test_case", "cc_platform", "temp")


if __name__ == "__main__":
    print(ConfigHandler.platform_temp_path)
