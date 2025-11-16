# -*- encoding: utf-8 -*-
'''
file       :test_logging.py
Date       : 2025/11/16 11:23:57
Author     : layman
Version    : 
Function   : 
Description: 
'''




import logging
import time
import sys

##只配置控制台
# logging.basicConfig(
#     level=logging.DEBUG,   
#     format='%(asctime)s.%(msecs)03d - %(name)-15s - %(levelname)-8s - [%(filename)s:%(lineno)d] - %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S'  
# )

##只配置文件
# logging.basicConfig(
#     filename='mylog.txt',
#     filemode='w',#a 追加 w 覆盖
#     encoding='utf-8',
#     level=logging.DEBUG,   
#     format='%(asctime)s.%(msecs)03d - %(name)-15s - %(levelname)-8s - [%(filename)s:%(lineno)d] - %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S'  
# )

##同时配置文件和控制台
logging.basicConfig(
    handlers=[
        logging.FileHandler('mylog.txt', encoding='utf-8',mode='w'),  # 文件处理器
        logging.StreamHandler(sys.stdout)                  # 控制台处理器
    ],

    level=logging.DEBUG,   
    format='%(asctime)s.%(msecs)03d - %(name)-15s - %(levelname)-8s - [%(filename)s:%(lineno)d] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'  
)

def measure_time(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        elapsed = end - start
        
        if elapsed < 0.001:  # 小于1毫秒
            elapsed_us = elapsed * 1000000
            print(f"⏰ {func.__name__} elapsed: {elapsed_us:.2f} us")
        elif elapsed < 1:  # 小于1秒
            elapsed_ms = elapsed * 1000
            print(f"⏰ {func.__name__} elapsed: {elapsed_ms:.2f} ms")
        else:  # 大于等于1秒
            print(f"⏰ {func.__name__} elapsed: {elapsed:.2f} s")
        
        return result
    return wrapper

@measure_time
def fun_test():
    for i in range(100):
        time.sleep(0.01)
    print("finish fun_test")
    logging.warning("finish fun_test")



@measure_time
def main():
    logging.info("info...")
    time.sleep(2)
    logging.error("errorrrrr ")
    fun_test()
        
if __name__ == '__main__':
    main()


