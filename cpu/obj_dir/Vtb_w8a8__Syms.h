// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VTB_W8A8__SYMS_H_
#define VERILATED_VTB_W8A8__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vtb_w8a8.h"

// INCLUDE MODULE CLASSES
#include "Vtb_w8a8___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES)Vtb_w8a8__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vtb_w8a8* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vtb_w8a8___024root             TOP;

    // SCOPE NAMES
    VerilatedScope __Vscope_tb_w8a8;

    // CONSTRUCTORS
    Vtb_w8a8__Syms(VerilatedContext* contextp, const char* namep, Vtb_w8a8* modelp);
    ~Vtb_w8a8__Syms();

    // METHODS
    const char* name() { return TOP.name(); }
};

#endif  // guard
