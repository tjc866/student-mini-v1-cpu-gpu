// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table implementation internals

#include "Vw8a8_lane__pch.h"
#include "Vw8a8_lane.h"
#include "Vw8a8_lane___024root.h"

// FUNCTIONS
Vw8a8_lane__Syms::~Vw8a8_lane__Syms()
{
}

Vw8a8_lane__Syms::Vw8a8_lane__Syms(VerilatedContext* contextp, const char* namep, Vw8a8_lane* modelp)
    : VerilatedSyms{contextp}
    // Setup internal state of the Syms class
    , __Vm_modelp{modelp}
    // Setup module instances
    , TOP{this, namep}
{
        // Check resources
        Verilated::stackCheck(1589);
    // Configure time unit / time precision
    _vm_contextp__->timeunit(-12);
    _vm_contextp__->timeprecision(-12);
    // Setup each module's pointers to their submodules
    // Setup each module's pointer back to symbol table (for public functions)
    TOP.__Vconfigure(true);
}
