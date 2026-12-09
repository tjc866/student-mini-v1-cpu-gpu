/* 占位文件（本地补，不属于原始交付包）。
 *
 * Makefile 的 OBJECTS 里有 cpu_operator_b0.o，但 cpu_operator_b0.c 没有随包
 * 交付。我们的 --limit 1 路径调用的是 software/student_mini_scalar.c 里的
 * student_mini_execute()，不引用本文件的符号。
 *
 * 空翻译单元只为满足 make；要复现旧的 b0 算子入口时需向课程方索取原文件。
 */
