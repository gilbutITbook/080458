day_of_week = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] 
title_line = ""


class Color:
    BLACK       = '\033[30m'  # (문자)검은색
    RED         = '\033[31m'  # (문자)빨간색
    BLUE        = '\033[34m'  # (문자)파란색
    RESET       = '\033[0m'  # 모두 리셋


for day in day_of_week:
    if day == "Sun":
        title_line += Color.RED + day + Color.RESET + " "
    elif day == "Sat":
        title_line+= Color.BLUE + day + Color.RESET + " "
    else:
        title_line+= Color.BLACK + day + Color.RESET + " "


print (title_line)
