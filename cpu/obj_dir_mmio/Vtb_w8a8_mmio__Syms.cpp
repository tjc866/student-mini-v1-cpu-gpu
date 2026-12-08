// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table implementation internals

#include "Vtb_w8a8_mmio__pch.h"
#include "Vtb_w8a8_mmio.h"
#include "Vtb_w8a8_mmio___024root.h"

// FUNCTIONS
Vtb_w8a8_mmio__Syms::~Vtb_w8a8_mmio__Syms()
{
}

Vtb_w8a8_mmio__Syms::Vtb_w8a8_mmio__Syms(VerilatedContext* contextp, const char* namep, Vtb_w8a8_mmio* modelp)
    : VerilatedSyms{contextp}
    // Setup internal state of the Syms class
    , __Vm_modelp{modelp}
    // Setup module instances
    , TOP{this, namep}
{
        // Check resources
        Verilated::stackCheck(1621);
    // Configure time unit / time precision
    _vm_contextp__->timeunit(-9);
    _vm_contextp__->timeprecision(-12);
    // Setup each module's pointers to their submodules
    // Setup each module's pointer back to symbol table (for public functions)
    TOP.__Vconfigure(true);
    // Setup scopes
    __Vscope_tb_w8a8_mmio.configure(this, name(), "tb_w8a8_mmio", "tb_w8a8_mmio", "<null>", -9, VerilatedScope::SCOPE_OTHER);
}
