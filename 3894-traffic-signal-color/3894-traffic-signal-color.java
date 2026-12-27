class Solution {
    public String trafficSignal(int timer) {
          String[] signals = {"Green", "Orange", "Red"};

        if (timer == 0) return signals[0];
        if (timer == 30) return signals[1];
        if (timer > 30 && timer <= 90) return signals[2];

        return "Invalid";
    }
}