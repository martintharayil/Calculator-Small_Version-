def add(n1,n2):
    return n1+n2

def sub(n1,n2):
    return n1-n2

def mul(n1,n2):
    return n1*n2

def div(n1,n2):
    return n1/n2

operations={
    "+":add,
    "-":sub,
    "*":mul,
    "/":div,
}

# print(operations["*"](4,8))


def cal():
    sa=True
    nu1=float(input("What is your first number? \n"))

    while sa:

        for sym in operations:
            print(sym)

        os=input("What is your operation ?  \n")
        nu2=float(input("What is your next number ?  \n"))
        ans=operations[os](nu1,nu2)
        print(f"{nu1} {os} {nu2} = {ans}")

        cc=input(f"type 'y' to continue with answer or 'n' to start again")

        if cc == "y":
            nu1=ans
        else:
            sa=False
            print("\n"*20)
            cal()

cal()
