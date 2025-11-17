from PIL import Image
import os


class Img:
    def __init__(self, in_, out, rows, columns, orr=True):
        if not os.path.isfile(in_):
            raise ValueError()
        self.__img_orig = Image.open(in_)
        self.__orr = (794, 1123) if orr else (1123, 794)
        if not out or out == ".":
            if not os.path.isdir("out"):
                os.mkdir("out")
            self.dir = "out"
        else:
            self.dir = out
        self.__width_orig, self.__height_orig = self.__img_orig.size
        self.__columns = columns
        self.__rows = rows
        self.__exp = in_.split(".")[-1]
        self.__grid = []
        self.__jump_l = int(self.__width_orig / columns)
        self.__jump_t = int(self.__height_orig / rows)
    
    @property
    def grid(self):
        return self.__grid

    @property
    def img_orig(self):
        return self.__img_orig
    
    @property
    def orr(self):
        return self.__orr

    @property
    def columns(self):
        return self.__columns
    
    @property
    def rows(self):
        return self.__rows
    
    @property
    def exp(self):
        return self.__exp
    
    @property
    def cell_left(self):
        return self.__jump_l
    
    def cell_top(self):
        return self.__jump_t

    @property
    def dir(self):
        return self.__dir
    
    @dir.setter
    def dir(self, x):
        if not isinstance(x, str):
            raise ValueError()
        if not x:
            raise ValueError()
        if x[-1] == "/":
            x = x[:-1]
        if x[0] == "/":
            x = x[1:]
        if os.path.isdir(x):
            self.__dir = x
            return
        raise ValueError()
    
    def dev(self):
        for i in range(self.rows):
            self.__grid.append([])
            for j in range(self.columns):
                w = self.__jump_l * j
                h = self.__jump_t * i
                cell = self.__img_orig.crop((w, h, w + self.__jump_l, h + self.__jump_t))
                cell = cell.resize(self.orr)
                cell.save(f"{self.__dir}/row-{i+1}_col-{j+1}.{self.__exp}")


if __name__ == "__main__":
    print("you\'ld start from \"__main__\"")