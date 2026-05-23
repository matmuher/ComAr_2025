1.

Assumptions:
+ Power depends linearly from frequency

![power_performance_plot.png](plot)

2.

Assumptions:

+ At any time there can be only IQ_SIZE instructions in states: F/D/wait
+ Instruction can wait only after decoding - as this is the only place with queue
+ To check for memory hazards it is needed to compare addresses. That can be done only after going through E1.
In case of hazard instruciton should stall there. But as we do not have queue after E1, we can't compare addresses.
+ What we can: after decoding check if addresses are equal. We do not need to compute address to say that sequentail __sw a0,-36(s0)__ and __lw a5,-36(s0)__ are working with the same memory location. So if addresses are the same - we do wait until precious memori operation is ready.

[Used trace](./instr.txt)

Got it from [godbolt](https://godbolt.org/z/jhzsMqsxv)

[Manual pipeline](./pipeline.csv)

When tried to increase IQ_SIZE (2 -> 4):

80 cycles -> 72 cycles

Thus, 10% performance benefit.
There are many register and memory hazards in the trace, for more register-ish trace, benefit is expected to be greater.

3.
