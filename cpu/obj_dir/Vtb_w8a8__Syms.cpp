// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table implementation internals

#include "Vtb_w8a8__pch.h"
#include "Vtb_w8a8.h"
#include "Vtb_w8a8___024root.h"

// FUNCTIONS
Vtb_w8a8__Syms::~Vtb_w8a8__Syms()
{
}

Vtb_w8a8__Syms::Vtb_w8a8__Syms(VerilatedContext* contextp, const char* namep, Vtb_w8a8* modelp)
    : VerilatedSyms{contextp}
    // Setup internal state of the Syms class
    , __Vm_modelp{modelp}
    // Setup module instances
    , TOP{this, namep}
{
        // Check resources
        Verilated::stackCheck(2310);
    // Configure time unit / time precision
    _vm_contextp__->timeunit(-9);
    _vm_contextp__->timeprecision(-12);
    // Setup each module's pointers to their submodules
    // Setup each module's pointer back to symbol table (for public functions)
    TOP.__Vconfigure(true);
    // Setup scopes
    __Vscope_tb_w8a8.configure(this, name(), "tb_w8a8", "tb_w8a8", "<null>", -9, VerilatedScope::SCOPE_OTHER);
}
