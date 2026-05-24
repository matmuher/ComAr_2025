1.

Assumptions:
+ Power depends linearly from frequency
+ Power ~ C_den * U**2 * f
+ Perf ~ f * IPC

Code for plots is in [script](ass1.py)

![plot](power_performance_plot.png)

We see that generally performant core is more power efficient, but efficient core wins at low perf values.
Mostly power-efficiency of performant core is caused by ability to gain the same perf using lower frequency (and lower U).
But U has minimun value. So at low frequencies U hits this minimum value and it becomes more benficial to choose core with just better C_dyn/IPC. 

2.

Assumptions:

+ At any time there can be only IQ_SIZE instructions in states: F/D/wait
+ Instruction can wait only after decoding - as this is the only place with queue
+ To check for memory hazards it is needed to compare addresses. That can be done only after going through E1.
In case of hazard instruciton should stall there. But as we do not have queue after E1, we can't compare addresses.
+ What we can: after decoding check if addresses are equal. We do not need to compute address to say that sequentail __sw a0,-36(s0)__ and __lw a5,-36(s0)__ are working with the same memory location. So if addresses are the same - we do wait until previous memori operation is ready.

[Used trace](./instr.txt) :

```
addi sp,sp,-48
sw ra,44(sp)
sw s0,40(sp)
addi s0,sp,48
sw a0,-36(s0)
lw a5,-36(s0)
bne a5,zero,.L2
li a5, 1
...
```

Got it from [godbolt](https://godbolt.org/z/jhzsMqsxv)

[Here is manual pipeline .csv](./pipeline.csv)

Snippet from .csv:
![alt text](pipeline_snippet.png)

When tried to increase IQ_SIZE (2 -> 4):

80 cycles -> 72 cycles

Thus, 10% performance benefit.
There are many register and memory hazards in the trace, for more register-ish trace, benefit is expected to be greater.

3.

Experiment:
Replace 9 specialized IQs with 1 common IQ. Remain overall number of FU and IQ entries the same. 

Patched gem5: https://github.com/matmuher/gem5

Results for GAPBS benchmark:

| Benchmark | 9 IQ (Split) | 1 IQ (Monolithic) | Δ IPC | Изменение |
|-----------|-------------|-------------------|-------|-----------|
| **bfs**   | 1.401951    | 1.192581          | -0.209370 | **-14.9%** |
| **bc**    | 1.453808    | 1.194567          | -0.259241 | **-17.8%** |
| **cc**    | 1.386306    | 1.178551          | -0.207755 | **-15.0%** |
| **pr**    | 1.428612    | 1.229823          | -0.198789 | **-13.9%** |
| **Среднее** | **1.417669** | **1.198881** | **-0.218789** | **-15.4%** |


Possible explanation:

1. Competition for resources: with 9 separate IQs, FP instructions were competing only with FP instructions for IQ entry.
Now as IQ became shared - they as well need to compete with Load/Store/Int etc. That affects load balancing.
