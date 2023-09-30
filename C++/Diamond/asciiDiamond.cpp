#include <iostream>
using namespace std;
string repeatString(const int count, const string bp)
{
    string h;
    for (int i = 0; i < count; i++)
        h += bp;
    return h;
}
string asciiDiamond(const int sideLen)
{
    string diamond;
    const string h = repeatString(sideLen, "* ") + '\n';
    const bool even = sideLen % 2 == 0;
    short c = -2;
    for (int i = sideLen - (even ? 2 : 1); i < sideLen; i += c)
    {
        const string s = repeatString(i / 2, "* ");
        string f = s + repeatString(sideLen - i, "  ") + s + '\n';
        if (i < 3)
        {
            c *= -1;
            if (even)
                f += f;
        }
        diamond += f;
    }
    return h + diamond + h;
}
int main()
{
    int a;
    while (true)
    {
        cout << "Enter zero for exit.\nEnter a side length of diamond... ";
        if (cin >> a && a > 0)
            cout << asciiDiamond(a);
        else
            return 0;
    }
}
// string repeatString(const int count, const string bp)
// {
//     string h;
//     for (int i = 0; i < count; i++)
//         h += bp;
//     return h;
// }
// string asciiDiamond(const int sideLen)
// {
//     string diamond;
//     const string h = repeatString(sideLen, "* ") + '\n';
//     const bool even = sideLen % 2 == 0;
//     short c = -2;
//     for (int i = sideLen - (even ? 2 : 1); i < sideLen; i += c)
//     {
//         const string s = repeatString(i / 2, "* ");
//         string f = s + repeatString(sideLen - i, "  ") + s + '\n';
//         if (i < 3)
//         {
//             c *= -1;
//             if (even)
//                 f += f;
//         }
//         diamond += f;
//     }
//     return h + diamond + h;
// }
// int main()
// {
//     int a;
//     while (true)
//     {
//         cout << "Enter zero for exit.\nEnter a side length of diamond... ";
//         if (cin >> a && a > 0)
//             cout << asciiDiamond(a);
//         else
//             return 0;
//     }
// }