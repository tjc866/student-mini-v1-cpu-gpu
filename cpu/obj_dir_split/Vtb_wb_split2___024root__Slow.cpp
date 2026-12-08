// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_wb_split2.h for the primary calling header

#include "Vtb_wb_split2__pch.h"
#include "Vtb_wb_split2__Syms.h"
#include "Vtb_wb_split2___024root.h"

void Vtb_wb_split2___024root___ctor_var_reset(Vtb_wb_split2___024root* vlSelf);

Vtb_wb_split2___024root::Vtb_wb_split2___024root(Vtb_wb_split2__Syms* symsp, const char* v__name)
    : VerilatedModule{v__name}
    , __VdlySched{*symsp->_vm_contextp__}
    , vlSymsp{symsp}
 {
    // Reset structure values
    Vtb_wb_split2___024root___ctor_var_reset(this);
}

void Vtb_wb_split2___024root::__Vconfigure(bool first) {
    (void)first;  // Prevent unused variable warning
}

Vtb_wb_split2___024root::~Vtb_wb_split2___024root() {
}
