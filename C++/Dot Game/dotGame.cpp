#include <iostream>
#include <time.h>
using std::cout;
using std::string;

const unsigned short w_width = 30, w_height = 20;
const char wall = 219, food = 232, empty = ' ';
char feild[w_height][w_width];
string sBuf, snake;

struct pos
{
    unsigned short x;
    unsigned short y;
};
pos foodPos;

struct L2D
{
    void (*funci)(unsigned short i) = [](unsigned short i) -> void {};
    void (*funcj)(unsigned short i, unsigned short j) = [](unsigned short i, unsigned short j) -> void {};
};
void loop2D(L2D args)
{
    for (unsigned short i = 0; i < w_height; i++)
    {
        for (unsigned short j = 0; j < w_width; j++)
        {
            args.funcj(i, j);
        }
        args.funci(i);
    }
}

void loop2D2(void (*funci)(unsigned short i), void (*funcj)(unsigned short i, unsigned short j))
{
    for (unsigned short i = 0; i < w_height; i++)
    {
        for (unsigned short j = 0; j < w_width; j++)
        {
            funcj(i, j);
        }
        funci(i);
    }
}

void print()
{
    loop2D({.funci = [](unsigned short i) -> void
            {
                sBuf += '\n';
            },
            .funcj = [](unsigned short i, unsigned short j) -> void
            {
                sBuf += string(2, feild[i][j]);
            }});
    cout << sBuf;
    sBuf.clear();
}

unsigned short randPos(unsigned short max)
{
    return rand() % (max - 2) + 1;
}

void makeFood()
{
    srand(time(0));
    feild[foodPos.y = randPos(w_height)][foodPos.x = randPos(w_width)] = food;
}

void scene(unsigned short i, unsigned short j)
{
    if (i != 0 && i != w_height - 1)
    {
        if (j != 0 && j != w_width - 1)
            feild[i][j] = empty;
        else
            feild[i][j] = wall;
    }
    else
        feild[i][j] = wall;
    makeFood();
}

int main()
{
    loop2D({.funcj = scene});
    print();
    return 0;
}

// void tabeAval(unsigned short i){
//     // code...
// }
// void tabedovom(unsigned short i, unsigned short j){
//     // code...
// }
// int main()
// {
//     loop2D2(tabeAval, tabedovom);
//     return 0;
// }