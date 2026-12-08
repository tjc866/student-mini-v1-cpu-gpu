// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_wb_split2.h for the primary calling header

#ifndef VERILATED_VTB_WB_SPLIT2___024ROOT_H_
#define VERILATED_VTB_WB_SPLIT2___024ROOT_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"


class Vtb_wb_split2__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_wb_split2___024root final : public VerilatedModule {
  public:

    // DESIGN SPECIFIC STATE
    CData/*0:0*/ tb_wb_split2__DOT__clk;
    CData/*0:0*/ tb_wb_split2__DOT__m_cyc;
    CData/*0:0*/ tb_wb_split2__DOT__m_stb;
    CData/*0:0*/ tb_wb_split2__DOT__m_we;
    CData/*0:0*/ tb_wb_split2__DOT__a_cyc;
    CData/*0:0*/ tb_wb_split2__DOT__a_stb;
    CData/*0:0*/ tb_wb_split2__DOT__b_cyc;
    CData/*0:0*/ tb_wb_split2__DOT__b_stb;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __Vtrigprevexpr___TOP__tb_wb_split2__DOT__clk__0;
    CData/*0:0*/ __VactContinue;
    IData/*29:0*/ tb_wb_split2__DOT__m_adr;
    IData/*31:0*/ tb_wb_split2__DOT__m_wdat;
    IData/*31:0*/ tb_wb_split2__DOT__m_rdat;
    IData/*31:0*/ tb_wb_split2__DOT__win;
    IData/*31:0*/ tb_wb_split2__DOT__errors;
    IData/*31:0*/ __VactIterCount;
    VlUnpacked<IData/*31:0*/, 64> tb_wb_split2__DOT__mem;
    VlDelayScheduler __VdlySched;
    VlTriggerScheduler __VtrigSched_h3025636c__0;
    VlTriggerScheduler __VtrigSched_h302562ad__0;
    VlTriggerVec<1> __VstlTriggered;
    VlTriggerVec<3> __VactTriggered;
    VlTriggerVec<3> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vtb_wb_split2__Syms* const vlSymsp;

    // CONSTRUCTORS
    Vtb_wb_split2___024root(Vtb_wb_split2__Syms* symsp, const char* v__name);
    ~Vtb_wb_split2___024root();
    VL_UNCOPYABLE(Vtb_wb_split2___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
