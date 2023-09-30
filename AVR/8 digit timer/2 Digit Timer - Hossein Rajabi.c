/*
 * 2 Digit Timer - Hossein Rajabi.c
 *
 * Created: 4/23/2023 6:57:04 PM
 * Author: Hobart
 */

#include <delay.h>
#include <io.h>
 
void display_ms(int num, char max_digit_count, char duration_ms);

char ref[10] = {0xC0, 0xF9, 0xA4, 0xB0, 0x99, 0x92, 0x82, 0xF8, 0x80, 0x90};

void main(void)
{
    /*
    * port C for 7 segment input
    * port d for selection by order of lower to higher place value (0 lowest, 7 highest value)
    * function of display is capabale of outputing upto 8 digits or less
    * Hossein Rajabi
    */
    int time = 0;
    DDRC = 0xFF;
    DDRD = 0xFF;
    
    while(1){
        display_ms(time, 8, 1000);
        time++;
        if(time == 1000000){
           time = 0;
        }
    }
}

void display_ms(int num, char max_digit_count, char duration_ms){
    const char step_ms = 1, step = max_digit_count * step_ms;
    char count, position;
    int _num = num; 
    
    while(duration_ms >= step){
        count = max_digit_count;
        position = 1;
        _num = num; 
        while(count > 0){
            PORTD = position;
            if(_num == 0){
                PORTC = ref[0];
            } else {
                PORTC = ref[_num % 10];
                _num = _num / 10;
            }
			position *= 2;
			count--;
            delay_ms(step_ms);
		}
        duration_ms -= step;
	}
    
    delay_ms(duration_ms % step);
}

