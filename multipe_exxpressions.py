while True:
    try:
        num1,num2=eval(input("enter a number and seperate it by a comma."))
        result=num1/num2
        print("the result is ",result)

    except ZeroDivisionError:
        print("denominator cannot be zero")

    except SyntaxError:
        print("the comma is missing,make sure to add a comma")
    except:
        print("wrong input")
    else:
        print("no exception")
    finally:
        print("this will execute no matter what😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎😎")