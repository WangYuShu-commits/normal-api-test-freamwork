import os.path
# 本来想用ruamel.yaml来更新yaml文件，奈何技术不行没找到方法
# import ruamel.yaml
import yaml.scanner

from idoc_api_test.config.setting import ConfigHandler
from idoc_api_test.tools.logControl import ERROR


class YamlControl:
    def __init__(self, file):
        self.file = file

    def get_yaml_data(self) -> dict:
        """
        获取yaml文件中的数据
        :return:
        """
        # 判断文件是否存在
        if os.path.exists(self.file):
            with open(self.file, mode='r', encoding="UTF-8") as f:
                res = yaml.load(f, Loader=yaml.FullLoader)
                return res
        else:
            raise FileNotFoundError("文件路径不存在")

    # 换了个思路，没必要去将全局变量写入yaml中，直接写到全局变量的global类中，yaml的写入方法看其它地方有没有用
    # 上面的思路是能实现跑通的，但是global类中的数据不能直接看到，还是用yaml的写入
    def write_yaml_data(self, key: str, value):
        """
        yaml文件写入
        :param key:自定义变量名称
        :param value: 写入的值
        :return:
        """
        try:
            if os.path.exists(self.file):
                # 生成当前传入数据的字典和以前数据的字典
                new_dict = {key: value}
                __dict = self.get_yaml_data()
                # 如果以前的字典为空，那就设置为空字典，不然下面的 in 方法会报错
                if __dict is None:
                    __dict = {}
                # 如果key不在当前已有的数据中，就追加模式写入
                if key not in __dict:
                    with open(self.file, mode="a+", encoding="UTF-8") as f:
                        yaml.dump(data=new_dict, stream=f, allow_unicode=True)
                else:
                    # 如果key在当前已有的数据中，重新赋值，并覆写
                    __dict[key] = value
                    with open(self.file, mode="w", encoding="UTF-8") as f:
                        yaml.dump(data=__dict, stream=f, allow_unicode=True, sort_keys=False)
            else:
                raise FileNotFoundError("文件路径不存在")
        except BaseException as e:
            ERROR.logger.error("yaml文件写入失败")
            ERROR.logger.error(e.args)


if __name__ == "__main__":
    config_path = ConfigHandler.config_path
    config_read = YamlControl(config_path)
    host = config_read.get_yaml_data()["Host"]
    print(host)

    cache_path = ConfigHandler.cache_path
    cache_write = YamlControl(cache_path)
    write = cache_write.write_yaml_data("host", host)

    demo_path = os.path.join(ConfigHandler.data_path, "demo.yaml")
    config_read = YamlControl(demo_path)
    print(config_read)
    url = config_read.get_yaml_data()
    print(url)


    # # pass
    # # # # 读取的测试
    # yaml_path = os.path.join(ConfigHandler.data_path, "demo.yaml")
    # config_read = YamlControl(yaml_path)
    # a = config_read.get_yaml_data()
    # b = a[0]["data"]["teamID"]
    # if "${" in b and "}" in b:
    #     b1 = b.split("${Host}")[1]
    # # b =
    # print(b, type(a))


# 写入的测试
# token_value = "'ds.sid': 'ds:sess:ab159795-cd10-4471-9b5d-27cb98b2f513', 'ds.sid.sig': 'oOrBrEEricuMhrZnMbVDAYvCNjk'"
# write_path = ConfigHandler.cache_path
# print(write_path)
# config_write = YamlControl(write_path)
# config_write.write_yaml_data("token", token_value)
# a = config_write.get_yaml_data()
# print(a["token"])
