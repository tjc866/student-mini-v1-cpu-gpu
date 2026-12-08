// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8_mmio.h for the primary calling header

#include "Vtb_w8a8_mmio__pch.h"
#include "Vtb_w8a8_mmio__Syms.h"
#include "Vtb_w8a8_mmio___024root.h"

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__stl(Vtb_w8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG

VL_ATTR_COLD void Vtb_w8a8_mmio___024root___eval_triggers__stl(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_triggers__stl\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VstlTriggered.set(0U, (IData)(vlSelfRef.__VstlFirstIteration));
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtb_w8a8_mmio___024root___dump_triggers__stl(vlSelf);
    }
#endif
}
