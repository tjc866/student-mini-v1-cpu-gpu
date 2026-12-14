// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vw8a8_lane.h for the primary calling header

#ifndef VERILATED_VW8A8_LANE___024ROOT_H_
#define VERILATED_VW8A8_LANE___024ROOT_H_  // guard

#include "verilated.h"


class Vw8a8_lane__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vw8a8_lane___024root final : public VerilatedModule {
  public:

    // DESIGN SPECIFIC STATE
    VL_IN8(clk_i,0,0);
    VL_IN8(rst_ni,0,0);
    VL_IN8(in_valid_i,0,0);
    VL_IN8(in_op_i,1,0);
    VL_OUT8(out_valid_o,0,0);
    VL_OUT8(out_status_o,1,0);
    CData/*0:0*/ w8a8_lane__DOT__scale_valid;
    CData/*0:0*/ w8a8_lane__DOT__invalid_scale;
    CData/*3:0*/ w8a8_lane__DOT__g_reg__DOT__valid_q;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __VicoFirstIteration;
    CData/*0:0*/ __Vtrigprevexpr___TOP__clk_i__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__rst_ni__0;
    CData/*0:0*/ __VactContinue;
    VL_IN(in_scale_i,31,0);
    VL_OUT(out_result_o,31,0);
    IData/*31:0*/ w8a8_lane__DOT__result_d;
    IData/*31:0*/ __VactIterCount;
    VL_IN64(in_value_i,63,0);
    VlUnpacked<IData/*31:0*/, 3> w8a8_lane__DOT__g_reg__DOT__result_q;
    VlUnpacked<CData/*1:0*/, 3> w8a8_lane__DOT__g_reg__DOT__status_q;
    VlTriggerVec<1> __VstlTriggered;
    VlTriggerVec<1> __VicoTriggered;
    VlTriggerVec<2> __VactTriggered;
    VlTriggerVec<2> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vw8a8_lane__Syms* const vlSymsp;

    // CONSTRUCTORS
    Vw8a8_lane___024root(Vw8a8_lane__Syms* symsp, const char* v__name);
    ~Vw8a8_lane___024root();
    VL_UNCOPYABLE(Vw8a8_lane___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
