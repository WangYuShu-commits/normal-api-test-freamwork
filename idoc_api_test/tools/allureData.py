import json

from idoc_api_test.config.setting import ConfigHandler


# 获取allure文件中的执行数据，并返回
class CaseCount:
    def __init__(self):
        self.data = self.get_case_count()

    @staticmethod
    def get_case_count():
        filename = ConfigHandler.report_path + "/history/history-trend.json"
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)[0]["data"]
            return data

    # 用例执行总数
    def total_count(self):
        return self.data["total"]

    # 用例成功数
    def pass_count(self):
        return self.data["passed"]

    # 用例失败数
    def failed_count(self):
        return self.data["failed"]

    # 用例跳过数
    def skip_count(self):
        return self.data["skipped"]

    # 用例异常数
    def broken_count(self):
        return self.data["broken"]


if __name__ == "__main__":
    a = CaseCount()
    print(a.total_count())
