/*
 * 2 Digit Timer.c
 *
 * Created: 4/23/2023 9:21:54 PM
 * Author: Hobart
 */
 
#include <delay.h>
#include <io.h>
 
void main(void)
{
    char ref[10] = {0xC0, 0xF9, 0xA4, 0xB0, 0x99, 0x92, 0x82, 0xF8, 0x80, 0x90};
    char time = 0, i = 100;
    DDRC = 0xFF;
    DDRD = 0xFF;
    
    while(1){
        
        for(i = 100; i > 0; i--){
           PORTD = 0b00000001;
           PORTC = ref[time % 10];
           delay_ms(5);
           PORTD = 0b00000010;
           PORTC = ref[time / 10];
           delay_ms(5);
        }
        
        time++;
        if(time == 100){
           time = 0;
        }
    }
}
