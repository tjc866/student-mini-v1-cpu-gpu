// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vw8a8_mmio.h for the primary calling header

#ifndef VERILATED_VW8A8_MMIO___024ROOT_H_
#define VERILATED_VW8A8_MMIO___024ROOT_H_  // guard

#include "verilated.h"


class Vw8a8_mmio__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vw8a8_mmio___024root final : public VerilatedModule {
  public:

    // DESIGN SPECIFIC STATE
    VL_IN8(clk_i,0,0);
    VL_IN8(rst_ni,0,0);
    VL_IN8(sel_i,0,0);
    VL_IN8(cyc_i,0,0);
    VL_IN8(stb_i,0,0);
    VL_IN8(we_i,0,0);
    VL_OUT8(ack_o,0,0);
    CData/*1:0*/ w8a8_mmio__DOT__status_q;
    CData/*0:0*/ w8a8_mmio__DOT__scale_valid;
    CData/*0:0*/ w8a8_mmio__DOT__invalid_scale;
    CData/*0:0*/ w8a8_mmio__DOT__hi_misfit;
    CData/*0:0*/ w8a8_mmio__DOT__req;
    CData/*0:0*/ w8a8_mmio__DOT__ack_q;
    CData/*0:0*/ w8a8_mmio__DOT__we_q;
    CData/*3:0*/ w8a8_mmio__DOT__adr_q;
    CData/*0:0*/ w8a8_mmio__DOT__wr;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __VicoFirstIteration;
    CData/*0:0*/ __Vtrigprevexpr___TOP__clk_i__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__rst_ni__0;
    CData/*0:0*/ __VactContinue;
    VL_IN(adr_i,29,0);
    VL_IN(dat_i,31,0);
    VL_OUT(dat_o,31,0);
    IData/*31:0*/ w8a8_mmio__DOT__op_q;
    IData/*31:0*/ w8a8_mmio__DOT__lo_q;
    IData/*31:0*/ w8a8_mmio__DOT__hi_q;
    IData/*31:0*/ w8a8_mmio__DOT__scale_q;
    IData/*31:0*/ w8a8_mmio__DOT__dat_q;
    IData/*31:0*/ __VactIterCount;
    VlTriggerVec<1> __VstlTriggered;
    VlTriggerVec<1> __VicoTriggered;
    VlTriggerVec<2> __VactTriggered;
    VlTriggerVec<2> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vw8a8_mmio__Syms* const vlSymsp;

    // CONSTRUCTORS
    Vw8a8_mmio___024root(Vw8a8_mmio__Syms* symsp, const char* v__name);
    ~Vw8a8_mmio___024root();
    VL_UNCOPYABLE(Vw8a8_mmio___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
