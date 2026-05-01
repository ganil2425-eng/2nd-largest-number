#include <stdio.h>

int main() {
    int num[3];
    int sum = 0;
    for(int i=0; i<3; i++)
    {
        printf("Enter 1 number: ");
        scanf("%d", &num[i]);
        sum += num[i];
    }
    
    int min = num[0];
    
    for(int i=1; i<3; i++)
    {
        if(num[i]<min)
        {
            min = num[i];
        }
    }
    
    int max = num[0];
    
    for(int i=1; i<3; i++)
    {
        if(num[i]>max)
        {
            max = num[i];
        }
    }
    
    int second_largest_no = sum-(min+max);
    printf("Second largest number is: %d\n", second_largest_no);
    
    return 0;
}