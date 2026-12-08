// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_wb_split2.h for the primary calling header

#include "Vtb_wb_split2__pch.h"
#include "Vtb_wb_split2__Syms.h"
#include "Vtb_wb_split2___024root.h"

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_wb_split2___024root___dump_triggers__stl(Vtb_wb_split2___024root* vlSelf);
#endif  // VL_DEBUG

VL_ATTR_COLD void Vtb_wb_split2___024root___eval_triggers__stl(Vtb_wb_split2___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_wb_split2__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_wb_split2___024root___eval_triggers__stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VstlTriggered.set(0U, (IData)(vlSelfRef.__VstlFirstIteration));
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtb_wb_split2___024root___dump_triggers__stl(vlSelf);
    }
#endif
}
