from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.allureData import CaseCount
from idoc_api_test.tools.logControl import ERROR
from idoc_api_test.tools.logDecorator import log_decorator
from idoc_api_test.tools.yamlControl import YamlControl
import requests


class FeishuNotice:
    def __init__(self):
        # 获取配置文件中的飞书webhook链接
        self.config = ConfigHandler()
        self.data = YamlControl(self.config.config_path).get_yaml_data()
        self.get_feishu = self.data["webhook"]
        # 获取当前执行结果
        self.allureData = CaseCount()
        self.PASS = self.allureData.pass_count()
        self.FAILED = self.allureData.failed_count()
        self.BROKEN = self.allureData.broken_count()
        self.SKIP = self.allureData.skip_count()
        self.TOTAL = self.allureData.total_count()
        # 获取项目相关信息
        self.name = self.data["ProjectName"]
        self.host = self.data["Host"]
        self.account = self.data["super_admin"]

    def push_report(self):
        # 飞书默认的请求头
        headers = {
            "Content-Type": "application/json;charset=UTF-8"
        }
        # 通过初始化的值来拼接body，先写这些，等把Jenkins弄好了之后要把报告的地址也写进去
        body = {
            "msg_type": "text",
            "content": {
                "text": f"{self.name}自动化通知 \n"
                        f"测试地址为{self.host} \n"
                        f"测试账号为{self.account} \n"
                        f"测试用例总数为{self.TOTAL} \n"
                        f"通过数量为{self.PASS},失败数量为{self.FAILED},异常数量为{self.BROKEN},跳过数量为{self.SKIP} \n"
                        f"测试报告地址为：http://192.168.0.55:9090/view/%E6%B5%8B%E8%AF%95/job/%E6%8E%A5%E5%8F%A3%E8%87%AA%E5%8A%A8%E5%8C%96/default/_e68ea5_e58fa3_e887aa_e58aa8_e58c96_e6b58b_e8af95_e68aa5_e5918a/"
            }
        }
        # 发送请求，请求异常时报错
        chat_rob = requests.post(url=self.get_feishu, json=body, headers=headers)
        data = chat_rob.json()
        if data["StatusMessage"] != "success":
            ERROR.logger.error("发送飞书消息失败，请检查")


if __name__ == '__main__':
    d = FeishuNotice()
    print(d.push_report())
