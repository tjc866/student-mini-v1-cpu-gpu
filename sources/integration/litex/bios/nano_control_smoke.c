/* 占位文件（本地补，不属于原始交付包）。
 *
 * 交付包的 integration/litex/bios/Makefile 把 nano_control_smoke.o 列进了
 * OBJECTS，但对应的 .c 文件没有随包交付。本包实际使用的入口是
 * student_mini_session.c（用 define_init_func 自注册，启动时打印
 * STUDENT_CPU_COMPLETE），没有任何代码引用本文件的符号。
 *
 * 因此这里放一个空翻译单元：只为了让 make 找到编译目标，不改变固件行为。
 * 如果以后要复现 control-smoke 模式，需要向课程方索取原始的
 * nano_control_smoke.c，而不是往这个文件里补逻辑。
 */
