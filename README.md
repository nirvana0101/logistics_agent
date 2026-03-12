这是一个function call 需求，,有大量的api
需要编写tools 这一点AI来编程不太难 
接下来要借助google的genai 来实现 我了解到genai 有一个功能是可以自动调用tools自动循环
实现过程中需要注意的是
1. 如何精准识别到用户的问题是否匹配到tools 中的函数
2. 缺乏参数的时候，如何提示用户输入参数

只测试了get_tracking_status 这个函数，需要更多测试完善边缘情况 
需要更好的提示引导用户，比如用户输入了错误的参数，需要提示用户输入正确的参数

配置你的api-key
 运行python main.py 输入问题即可进行测试