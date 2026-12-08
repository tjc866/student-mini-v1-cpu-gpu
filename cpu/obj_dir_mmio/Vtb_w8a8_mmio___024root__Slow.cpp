// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8_mmio.h for the primary calling header

#include "Vtb_w8a8_mmio__pch.h"
#include "Vtb_w8a8_mmio__Syms.h"
#include "Vtb_w8a8_mmio___024root.h"

void Vtb_w8a8_mmio___024root___ctor_var_reset(Vtb_w8a8_mmio___024root* vlSelf);

Vtb_w8a8_mmio___024root::Vtb_w8a8_mmio___024root(Vtb_w8a8_mmio__Syms* symsp, const char* v__name)
    : VerilatedModule{v__name}
    , __VdlySched{*symsp->_vm_contextp__}
    , vlSymsp{symsp}
 {
    // Reset structure values
    Vtb_w8a8_mmio___024root___ctor_var_reset(this);
}

void Vtb_w8a8_mmio___024root::__Vconfigure(bool first) {
    (void)first;  // Prevent unused variable warning
}

Vtb_w8a8_mmio___024root::~Vtb_w8a8_mmio___024root() {
}
