import logging
from logging import handlers
import colorlog
from idoc_api_test.config.setting import ConfigHandler


class LogHandler:
    # 日志级别关系映射
    level_relations = {
        "debug": logging.DEBUG,
        "info": logging.INFO,
        "warning": logging.WARNING,
        "error": logging.ERROR,
        "crit": logging.CRITICAL
    }

    def __init__(self, __filename, level='info', when="D", backCount=3, fmt='%%(levelname)-8s%(asctime)s '
                                                                            '%(name)s:%(filename)s:%(lineno)d %(message)s'):
        self.logger = logging.getLogger(__filename)
        self.log_colors_config = {
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red'
        }
        formatter = colorlog.ColoredFormatter(
            '%(log_color)s[%(asctime)s] [%(name)s] [%(levelname)s]: %(message)s',
            log_colors=self.log_colors_config)

        # 设置日志格式
        format_str = logging.Formatter(fmt)
        # 设置日志级别
        self.logger.setLevel(self.level_relations.get(level))
        # 创建一个输出的对象
        sh = logging.StreamHandler()
        # 设置输出的格式
        sh.setFormatter(formatter)
        # 设置输出到文件中
        th = handlers.TimedRotatingFileHandler(filename=__filename, when=when, backupCount=backCount, encoding="UTF-8")
        """
        实例化TimedRotatingFileHandler
        backupCount是备份文件的个数，如果超过这个个数，就会自动删除，when是间隔的时间单位，单位有以下几种：
        S 秒
        M 分
        H 小时、
        D 天、
        W 每星期（interval==0时代表星期一）
        midnight 每天凌晨    
        """
        # 设置文件里写入的格式
        th.setFormatter(format_str)
        # 将创建的对象添加到logger里
        self.logger.addHandler(sh)
        self.logger.addHandler(th)
        self.log_path = ConfigHandler.log_path


INFO = LogHandler(ConfigHandler.info_log_path, level="info")
WARNING = LogHandler(ConfigHandler.warning_log_path, level="warning")
ERROR = LogHandler(ConfigHandler.error_log_path, level="error")

if __name__ == "__main__":
    # INFO.logger.info("测试")
    # 调试的时候会出现两条记录，是因为上面创建对应的对象，方便其它地方调用
    filename = ConfigHandler.info_log_path
    msg = LogHandler(filename, level="info")
    msg.logger.info("调试")
