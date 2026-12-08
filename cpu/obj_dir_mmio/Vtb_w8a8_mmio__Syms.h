// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Symbol table internal header
//
// Internal details; most calling programs do not need this header,
// unless using verilator public meta comments.

#ifndef VERILATED_VTB_W8A8_MMIO__SYMS_H_
#define VERILATED_VTB_W8A8_MMIO__SYMS_H_  // guard

#include "verilated.h"

// INCLUDE MODEL CLASS

#include "Vtb_w8a8_mmio.h"

// INCLUDE MODULE CLASSES
#include "Vtb_w8a8_mmio___024root.h"

// SYMS CLASS (contains all model state)
class alignas(VL_CACHE_LINE_BYTES)Vtb_w8a8_mmio__Syms final : public VerilatedSyms {
  public:
    // INTERNAL STATE
    Vtb_w8a8_mmio* const __Vm_modelp;
    VlDeleter __Vm_deleter;
    bool __Vm_didInit = false;

    // MODULE INSTANCE STATE
    Vtb_w8a8_mmio___024root        TOP;

    // SCOPE NAMES
    VerilatedScope __Vscope_tb_w8a8_mmio;

    // CONSTRUCTORS
    Vtb_w8a8_mmio__Syms(VerilatedContext* contextp, const char* namep, Vtb_w8a8_mmio* modelp);
    ~Vtb_w8a8_mmio__Syms();

    // METHODS
    const char* name() { return TOP.name(); }
};

#endif  // guard
