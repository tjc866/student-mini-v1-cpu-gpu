// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtb_w8a8.h for the primary calling header

#ifndef VERILATED_VTB_W8A8___024ROOT_H_
#define VERILATED_VTB_W8A8___024ROOT_H_  // guard

#include "verilated.h"
#include "verilated_timing.h"


class Vtb_w8a8__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtb_w8a8___024root final : public VerilatedModule {
  public:

    // DESIGN SPECIFIC STATE
    CData/*0:0*/ tb_w8a8__DOT__scale_valid;
    CData/*7:0*/ tb_w8a8__DOT__i8;
    CData/*0:0*/ tb_w8a8__DOT__invalid_scale;
    CData/*3:0*/ tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op;
    CData/*3:0*/ tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st;
    CData/*0:0*/ tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad;
    CData/*0:0*/ __VstlFirstIteration;
    CData/*0:0*/ __VactContinue;
    SData/*15:0*/ tb_w8a8__DOT__q5_11;
    IData/*31:0*/ tb_w8a8__DOT__q511_value;
    IData/*31:0*/ tb_w8a8__DOT__scale_bits;
    IData/*31:0*/ tb_w8a8__DOT__mismatches;
    IData/*31:0*/ tb_w8a8__DOT__checked;
    IData/*31:0*/ tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale;
    IData/*23:0*/ tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want;
    IData/*31:0*/ __VactIterCount;
    QData/*47:0*/ tb_w8a8__DOT__rq_value;
    QData/*63:0*/ tb_w8a8__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value;
    VlUnpacked<VlWide<4>/*127:0*/, 4741> tb_w8a8__DOT__vec;
    VlDelayScheduler __VdlySched;
    VlTriggerVec<1> __VstlTriggered;
    VlTriggerVec<1> __VactTriggered;
    VlTriggerVec<1> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vtb_w8a8__Syms* const vlSymsp;

    // CONSTRUCTORS
    Vtb_w8a8___024root(Vtb_w8a8__Syms* symsp, const char* v__name);
    ~Vtb_w8a8___024root();
    VL_UNCOPYABLE(Vtb_w8a8___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
