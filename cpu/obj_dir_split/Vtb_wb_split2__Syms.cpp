// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table implementation internals

#include "Vtb_wb_split2__pch.h"
#include "Vtb_wb_split2.h"
#include "Vtb_wb_split2___024root.h"

// FUNCTIONS
Vtb_wb_split2__Syms::~Vtb_wb_split2__Syms()
{
}

Vtb_wb_split2__Syms::Vtb_wb_split2__Syms(VerilatedContext* contextp, const char* namep, Vtb_wb_split2* modelp)
    : VerilatedSyms{contextp}
    // Setup internal state of the Syms class
    , __Vm_modelp{modelp}
    // Setup module instances
    , TOP{this, namep}
{
        // Check resources
        Verilated::stackCheck(158);
    // Configure time unit / time precision
    _vm_contextp__->timeunit(-9);
    _vm_contextp__->timeprecision(-12);
    // Setup each module's pointers to their submodules
    // Setup each module's pointer back to symbol table (for public functions)
    TOP.__Vconfigure(true);
    // Setup scopes
    __Vscope_tb_wb_split2.configure(this, name(), "tb_wb_split2", "tb_wb_split2", "<null>", -9, VerilatedScope::SCOPE_OTHER);
}
