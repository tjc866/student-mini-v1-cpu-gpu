/* 占位文件（本地补，不属于原始交付包）。
 *
 * Makefile 的 OBJECTS 里有 nano_session.o，但 nano_session.c 没有随包交付。
 * 本包的 NanoChat 会话走的是 native/selected image 那套脚本，与
 * student_mini_session.c（我们 --limit 1 使用的入口）无关，且没有代码引用
 * 本文件的符号。
 *
 * 空翻译单元只为满足 make；需要真实会话逻辑时，应向课程方索取原文件。
 */
