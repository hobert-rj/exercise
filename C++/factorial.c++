#include <iostream>
using namespace std;

int main()
{
    while (true)
    {
        int num;
        cout << "Enter number... ";
        cin >> num;
        long long s = num;
        while (--num)
        {
            s *= num;
        }
        cout << "Result: " << s << endl;
        cout << "Do you want to continue? y/n" << endl;
        char a;
        cin >> a;
        if (a == 'n' || a == 'N')
            break;
    }
}
