import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.StringTokenizer;

public class TookMeForeverToSeeCombiningWASNTAllowedAndItemsWERENTREMOVED {
    public static void main(String [] args) throws IOException {
        BufferedReader kb=new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer line=new StringTokenizer(kb.readLine());
        int numItems=Integer.parseInt(line.nextToken());
        int numCoupons=Integer.parseInt(line.nextToken());
        line=new StringTokenizer(kb.readLine());
        ArrayList<Integer> items=new ArrayList<>(numItems);
        ArrayList<Integer> coupons=new ArrayList<>(numCoupons);
        for(int a=0;a<numItems;a++)
            items.add(Integer.parseInt(line.nextToken()));
        line=new StringTokenizer(kb.readLine());
        for(int a=0;a<numCoupons;a++)
            coupons.add(Integer.parseInt(line.nextToken()));
        Collections.sort(coupons);
        long total=0;
        for(int a:coupons){
            int index=search(items,a);

            if(items.size()!=0&&items.get(index)<=a)
                total+=items.get(index);
        }
        System.out.println(total);
    }
    public static int search(ArrayList<Integer> items, int coupon){
        int min=0;
        int max=items.size()-1;
        while(min+1<max){
            int mid=(min+max)/2;
            if(items.get(mid)<coupon)
                min=mid;
            else if(items.get(mid)>coupon)
                max=mid;
            else
                return mid;
        }
        if(coupon>=items.get(max))
            return max;
        else
            return min;
    }
}
