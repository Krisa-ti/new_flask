from flask import  Flask, redirect,render_template, url_for,session
from flask import request

app=Flask(__name__)
app.secret_key = '1234'
@app.route('/')
def index():
    msg="my name is caojianhua, China up!"
    return render_template("index.html",data=msg)

@app.route('/news')   #增加一个news页面
def newspage():
    newsContent="全国上下一心支持武汉，武汉加油！"
    return render_template("news.html",data=newsContent)

# app.route('/product')  #增加一个product页面
# def productpage():    
#     return render_template("product.html")

@app.route('/product/<a>',methods=['GET'])
def productpage(a):
    return render_template("product.html",data=a)


@app.route('/login')
def loginpage():
    return render_template("login.html")

@app.route('/loginProcess',methods=['POST','GET'])
def loginProcesspage():
    if request.method=='POST':
        nm=request.form['nm']     #获取姓名文本框的输入值
        pwd=request.form['pwd']   #获取密码框的输入值
        if nm=='cao' and pwd=='123':
            session['username']=nm
            print(session['username'])
            #return render_template("index.html",data=nm)   #使用跳转html页面路由
            return redirect(url_for('index'))
        else:
            return 'the username or userpwd does not match!'
        

@app.route('/logout', methods=['POST'])
def logout():
    session.pop('username', None)  # 清除session中的username
    return redirect(url_for('index'))  # 重定向到首页或其他页面
                           
if __name__=="__main__":
    app.run(port=2020,host="127.0.0.1",debug=True)