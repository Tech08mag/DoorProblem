import random
import matplotlib.pyplot as plt
from scipy import stats


doors: list = [True, False, False]


iteration_list: list[int] = []
percent_list: list[float] = []


def show_graph():
    slope, intercept, r, p, std_err = stats.linregress(iteration_list, percent_list)
    print(f"y = {slope} * x + {intercept}")
    fig, ax = plt.subplots()
    ax.set_title('Door Problem')
    ax.set_xlabel('iterations in n')
    ax.set_ylabel('percent in %')
    mymodel = list(map(myfunc, iteration_list))
    plt.scatter(iteration_list, percent_list)
    plt.plot(list(map(myfunc, mymodel)))
    plt.show()


def myfunc(x):
    slope, intercept, r, p, std_err = stats.linregress(iteration_list, percent_list)
    return slope * x + intercept


def select():
    random_num = random.randint(0, 2)
    if doors[random_num]:
        return False
    else:
        return True


def main():
    wins: int = 0
    count: int = 1_000
    for i in range(count):
        if select():
            wins += 1
    percent: float = wins / count * 100
    percent_list.append(percent)
    if percent == 0:
        return False
    return True



if __name__ == "__main__":
    perc_0: bool = True
    iterations: int = 0
    graph_points: int = 1_000
    while perc_0:
        perc_0 = main()
        iterations += 1
        iteration_list.append(iterations)
        if(iterations == graph_points):
            show_graph()
            graph_points += 1000
