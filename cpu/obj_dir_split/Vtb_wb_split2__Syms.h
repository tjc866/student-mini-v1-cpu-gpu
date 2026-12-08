// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VTB_WB_SPLIT2__SYMS_H_
#define VERILATED_VTB_WB_SPLIT2__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vtb_wb_split2.h"

// INCLUDE MODULE CLASSES
#include "Vtb_wb_split2___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES)Vtb_wb_split2__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vtb_wb_split2* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vtb_wb_split2___024root        TOP;

    // SCOPE NAMES
    VerilatedScope __Vscope_tb_wb_split2;

    // CONSTRUCTORS
    Vtb_wb_split2__Syms(VerilatedContext* contextp, const char* namep, Vtb_wb_split2* modelp);
    ~Vtb_wb_split2__Syms();

    // METHODS
    const char* name() { return TOP.name(); }
};

#endif  // guard
