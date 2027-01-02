import torch
import math

def power_grid_forecast(consumption_data: torch.Tensor) -> int:
    """
    Forecast power consumption for day 15 using linear regression.
    
    Steps:
    1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    2) Perform linear regression on the detrended data using torch.linalg.
    3) Predict day 15's base consumption.
    4) Add the day 15 fluctuation back.
    5) Round, then add a 5% safety margin (rounded up).
    6) Return the final integer.
    
    Args:
        consumption_data: torch.Tensor of shape (10,) with daily consumption values
    Returns:
        int: Forecasted consumption with safety margin
    """

    X = [i for i in range(1, 11)]
    y = []
    for i in range(len(consumption_data)):

        temp = 10 * (torch.sin(torch.tensor((2 * torch.pi * (i + 1)) / 10)))

        y.append(consumption_data[i] - temp)
    

    def train_linear_regression(X, y):

        mean_x = sum(X) / len(X)
        mean_y = sum(y) / len(y)


        xi_x = [i - mean_x for i in X]
        yi_y = [i - mean_y for i in y]

        m = sum(i * j for i, j in zip(xi_x, yi_y)) / sum(i * i for i in xi_x)

        b = mean_y - (m * mean_x)

        return m, b 
    
    m, b = train_linear_regression(X, y)

    predict = (m * 15) + b
    fluctuation = 10 * (torch.sin(torch.tensor(2 * (torch.pi * 15) / 10)))

    final = torch.ceil(torch.round(predict + fluctuation) * 1.05)

    return int(final.item())















