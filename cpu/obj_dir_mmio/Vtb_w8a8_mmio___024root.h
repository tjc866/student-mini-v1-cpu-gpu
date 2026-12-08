// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_w8a8_mmio.h for the primary calling header

#ifndef VERILATED_VTB_W8A8_MMIO___024ROOT_H_
#define VERILATED_VTB_W8A8_MMIO___024ROOT_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"


class Vtb_w8a8_mmio__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_w8a8_mmio___024root final : public VerilatedModule {
  public:

    // DESIGN SPECIFIC STATE
    CData/*0:0*/ tb_w8a8_mmio__DOT__clk;
    CData/*0:0*/ tb_w8a8_mmio__DOT__rst_n;
    CData/*0:0*/ tb_w8a8_mmio__DOT__sel;
    CData/*0:0*/ tb_w8a8_mmio__DOT__cyc;
    CData/*0:0*/ tb_w8a8_mmio__DOT__stb;
    CData/*0:0*/ tb_w8a8_mmio__DOT__we;
    CData/*3:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op;
    CData/*3:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st;
    CData/*0:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad;
    CData/*1:0*/ tb_w8a8_mmio__DOT__dut__DOT__status_q;
    CData/*0:0*/ tb_w8a8_mmio__DOT__dut__DOT__scale_valid;
    CData/*7:0*/ tb_w8a8_mmio__DOT__dut__DOT__i8;
    CData/*0:0*/ tb_w8a8_mmio__DOT__dut__DOT__invalid_scale;
    CData/*0:0*/ tb_w8a8_mmio__DOT__dut__DOT__wr;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__clk__0;
    CData/*0:0*/ __Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__rst_n__0;
    CData/*0:0*/ __VactContinue;
    SData/*15:0*/ tb_w8a8_mmio__DOT__dut__DOT__q5_11;
    IData/*29:0*/ tb_w8a8_mmio__DOT__adr;
    IData/*31:0*/ tb_w8a8_mmio__DOT__wdat;
    IData/*31:0*/ tb_w8a8_mmio__DOT__rdat;
    IData/*31:0*/ tb_w8a8_mmio__DOT__mismatches;
    IData/*31:0*/ tb_w8a8_mmio__DOT__checked;
    IData/*31:0*/ tb_w8a8_mmio__DOT__skipped;
    IData/*31:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale;
    IData/*23:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want;
    IData/*31:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__res;
    IData/*31:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__sts;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__op_q;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__lo_q;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__hi_q;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__scale_q;
    IData/*31:0*/ tb_w8a8_mmio__DOT__dut__DOT__result_q;
    IData/*31:0*/ __VactIterCount;
    QData/*63:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value;
    VlUnpacked<VlWide<4>/*127:0*/, 4741> tb_w8a8_mmio__DOT__vec;
    VlDelayScheduler __VdlySched;
    VlTriggerScheduler __VtrigSched_h4e0dcd15__0;
    VlTriggerScheduler __VtrigSched_h4e0dcd54__0;
    VlTriggerVec<1> __VstlTriggered;
    VlTriggerVec<4> __VactTriggered;
    VlTriggerVec<4> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vtb_w8a8_mmio__Syms* const vlSymsp;

    // CONSTRUCTORS
    Vtb_w8a8_mmio___024root(Vtb_w8a8_mmio__Syms* symsp, const char* v__name);
    ~Vtb_w8a8_mmio___024root();
    VL_UNCOPYABLE(Vtb_w8a8_mmio___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
