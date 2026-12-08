// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtb_w8a8_mmio.h for the primary calling header

#include "Vtb_w8a8_mmio__pch.h"
#include "Vtb_w8a8_mmio__Syms.h"
#include "Vtb_w8a8_mmio___024root.h"

VL_INLINE_OPT VlCoroutine Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__0(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_initial__TOP__Vtiming__0\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Init
    IData/*31:0*/ tb_w8a8_mmio__DOT__unnamedblk1__DOT__i;
    tb_w8a8_mmio__DOT__unnamedblk1__DOT__i = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__0__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__0__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__0__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__0__d = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__1__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__1__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__1__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__1__d = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__2__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__2__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__2__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__2__d = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__3__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__3__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__3__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__3__d = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__4__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__4__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_write__4__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_write__4__d = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_read__5__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_read__5__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_read__5__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_read__5__d = 0;
    CData/*3:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_read__6__a;
    __Vtask_tb_w8a8_mmio__DOT__wb_read__6__a = 0;
    IData/*31:0*/ __Vtask_tb_w8a8_mmio__DOT__wb_read__6__d;
    __Vtask_tb_w8a8_mmio__DOT__wb_read__6__d = 0;
    VlWide<5>/*159:0*/ __Vtemp_1;
    // Body
    __Vtemp_1[0U] = 0x2e686578U;
    __Vtemp_1[1U] = 0x5f766563U;
    __Vtemp_1[2U] = 0x732f7462U;
    __Vtemp_1[3U] = 0x63746f72U;
    __Vtemp_1[4U] = 0x7665U;
    VL_READMEM_N(true, 128, 4741, 0, VL_CVT_PACK_STR_NW(5, __Vtemp_1)
                 ,  &(vlSelfRef.tb_w8a8_mmio__DOT__vec)
                 , 0, ~0ULL);
    vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__adr = 0U;
    vlSelfRef.tb_w8a8_mmio__DOT__wdat = 0U;
    co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                         nullptr, 
                                                         "@(negedge tb_w8a8_mmio.clk)", 
                                                         "rtl/tb_w8a8_mmio.sv", 
                                                         61);
    co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                         nullptr, 
                                                         "@(negedge tb_w8a8_mmio.clk)", 
                                                         "rtl/tb_w8a8_mmio.sv", 
                                                         61);
    co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                         nullptr, 
                                                         "@(negedge tb_w8a8_mmio.clk)", 
                                                         "rtl/tb_w8a8_mmio.sv", 
                                                         61);
    co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                         nullptr, 
                                                         "@(negedge tb_w8a8_mmio.clk)", 
                                                         "rtl/tb_w8a8_mmio.sv", 
                                                         61);
    vlSelfRef.tb_w8a8_mmio__DOT__rst_n = 1U;
    co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                         nullptr, 
                                                         "@(negedge tb_w8a8_mmio.clk)", 
                                                         "rtl/tb_w8a8_mmio.sv", 
                                                         63);
    co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                         nullptr, 
                                                         "@(negedge tb_w8a8_mmio.clk)", 
                                                         "rtl/tb_w8a8_mmio.sv", 
                                                         63);
    tb_w8a8_mmio__DOT__unnamedblk1__DOT__i = 0U;
    while (VL_GTS_III(32, 0x1285U, tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)) {
        {
            vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value 
                = (((QData)((IData)(((0x1284U >= (0x1fffU 
                                                  & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i))
                                      ? vlSelfRef.tb_w8a8_mmio__DOT__vec
                                     [(0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)][3U]
                                      : 0U))) << 0x20U) 
                   | (QData)((IData)(((0x1284U >= (0x1fffU 
                                                   & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i))
                                       ? vlSelfRef.tb_w8a8_mmio__DOT__vec
                                      [(0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)][2U]
                                       : 0U))));
            if ((0x1284U >= (0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i))) {
                vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale 
                    = vlSelfRef.tb_w8a8_mmio__DOT__vec
                    [(0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)][1U];
                vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want 
                    = (0xffffffU & vlSelfRef.tb_w8a8_mmio__DOT__vec
                       [(0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)][0U]);
            } else {
                vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale = 0U;
                vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want = 0U;
            }
            vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op 
                = (((0x1284U >= (0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i))
                     ? vlSelfRef.tb_w8a8_mmio__DOT__vec
                    [(0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)][0U]
                     : 0U) >> 0x1cU);
            vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st 
                = (0xfU & (((0x1284U >= (0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i))
                             ? vlSelfRef.tb_w8a8_mmio__DOT__vec
                            [(0x1fffU & tb_w8a8_mmio__DOT__unnamedblk1__DOT__i)][0U]
                             : 0U) >> 0x18U));
            if (((1U == (IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op)) 
                 & (0xdU == (IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st)))) {
                vlSelfRef.tb_w8a8_mmio__DOT__skipped 
                    = ((IData)(1U) + vlSelfRef.tb_w8a8_mmio__DOT__skipped);
                goto __Vlabel1;
            }
            __Vtask_tb_w8a8_mmio__DOT__wb_write__0__d 
                = vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__0__a = 0U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 37);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_write__0__a;
            vlSelfRef.tb_w8a8_mmio__DOT__wdat = __Vtask_tb_w8a8_mmio__DOT__wb_write__0__d;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 39);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 40);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__1__d 
                = (IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value);
            __Vtask_tb_w8a8_mmio__DOT__wb_write__1__a = 1U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 37);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_write__1__a;
            vlSelfRef.tb_w8a8_mmio__DOT__wdat = __Vtask_tb_w8a8_mmio__DOT__wb_write__1__d;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 39);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 40);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__2__d 
                = (IData)((vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value 
                           >> 0x20U));
            __Vtask_tb_w8a8_mmio__DOT__wb_write__2__a = 2U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 37);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_write__2__a;
            vlSelfRef.tb_w8a8_mmio__DOT__wdat = __Vtask_tb_w8a8_mmio__DOT__wb_write__2__d;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 39);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 40);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__3__d 
                = vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__3__a = 3U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 37);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_write__3__a;
            vlSelfRef.tb_w8a8_mmio__DOT__wdat = __Vtask_tb_w8a8_mmio__DOT__wb_write__3__d;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 39);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 40);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__4__d = 1U;
            __Vtask_tb_w8a8_mmio__DOT__wb_write__4__a = 4U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 37);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_write__4__a;
            vlSelfRef.tb_w8a8_mmio__DOT__wdat = __Vtask_tb_w8a8_mmio__DOT__wb_write__4__d;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 39);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 40);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            __Vtask_tb_w8a8_mmio__DOT__wb_read__5__a = 5U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 45);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_read__5__a;
            co_await vlSelfRef.__VdlySched.delay(0x3e8ULL, 
                                                 nullptr, 
                                                 "rtl/tb_w8a8_mmio.sv", 
                                                 47);
            __Vtask_tb_w8a8_mmio__DOT__wb_read__5__d 
                = vlSelfRef.tb_w8a8_mmio__DOT__rdat;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 48);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 49);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__res 
                = __Vtask_tb_w8a8_mmio__DOT__wb_read__5__d;
            __Vtask_tb_w8a8_mmio__DOT__wb_read__6__a = 6U;
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 45);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 1U;
            vlSelfRef.tb_w8a8_mmio__DOT__we = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__adr = __Vtask_tb_w8a8_mmio__DOT__wb_read__6__a;
            co_await vlSelfRef.__VdlySched.delay(0x3e8ULL, 
                                                 nullptr, 
                                                 "rtl/tb_w8a8_mmio.sv", 
                                                 47);
            __Vtask_tb_w8a8_mmio__DOT__wb_read__6__d 
                = vlSelfRef.tb_w8a8_mmio__DOT__rdat;
            co_await vlSelfRef.__VtrigSched_h4e0dcd54__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(posedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 48);
            co_await vlSelfRef.__VtrigSched_h4e0dcd15__0.trigger(0U, 
                                                                 nullptr, 
                                                                 "@(negedge tb_w8a8_mmio.clk)", 
                                                                 "rtl/tb_w8a8_mmio.sv", 
                                                                 49);
            vlSelfRef.tb_w8a8_mmio__DOT__sel = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__cyc = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__stb = 0U;
            vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__sts 
                = __Vtask_tb_w8a8_mmio__DOT__wb_read__6__d;
            vlSelfRef.tb_w8a8_mmio__DOT__checked = 
                ((IData)(1U) + vlSelfRef.tb_w8a8_mmio__DOT__checked);
            vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 0U;
            if ((0U == (IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st))) {
                if ((0U != (3U & vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__sts))) {
                    vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                } else if ((1U == (IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op))) {
                    if (((0xffU & vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__res) 
                         != (0xffU & vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want))) {
                        vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                    }
                } else if (((0xffffU & vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__res) 
                            != (0xffffU & vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want))) {
                    vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                }
            } else if ((0xeU == (IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st))) {
                if ((1U != (3U & vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__sts))) {
                    vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad = 1U;
                }
            }
            if (vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__bad) {
                vlSelfRef.tb_w8a8_mmio__DOT__mismatches 
                    = ((IData)(1U) + vlSelfRef.tb_w8a8_mmio__DOT__mismatches);
                if (VL_UNLIKELY((0x14U >= vlSelfRef.tb_w8a8_mmio__DOT__mismatches))) {
                    VL_WRITEF_NX("MISMATCH #%0d op=%0# value=0x%016x scale=0x%08x st=%0d: hw(result=0x%08x status=%0#) want(%06x)\n",0,
                                 32,tb_w8a8_mmio__DOT__unnamedblk1__DOT__i,
                                 4,(IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__op),
                                 64,vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__value,
                                 32,vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__scale,
                                 4,(IData)(vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__st),
                                 32,vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__res,
                                 32,vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__sts,
                                 24,vlSelfRef.tb_w8a8_mmio__DOT__unnamedblk1__DOT__unnamedblk2__DOT__want);
                }
            }
            __Vlabel1: ;
        }
        tb_w8a8_mmio__DOT__unnamedblk1__DOT__i = ((IData)(1U) 
                                                  + tb_w8a8_mmio__DOT__unnamedblk1__DOT__i);
    }
    VL_WRITEF_NX("4741 rows, %0# checked, %0# skipped, %0# mismatches\n",0,
                 32,vlSelfRef.tb_w8a8_mmio__DOT__checked,
                 32,vlSelfRef.tb_w8a8_mmio__DOT__skipped,
                 32,vlSelfRef.tb_w8a8_mmio__DOT__mismatches);
    if (VL_UNLIKELY((0U != vlSelfRef.tb_w8a8_mmio__DOT__mismatches))) {
        VL_WRITEF_NX("[%0t] %%Fatal: tb_w8a8_mmio.sv:112: Assertion failed in %Ntb_w8a8_mmio: FAIL\n",0,
                     64,VL_TIME_UNITED_Q(1000),-9,vlSymsp->name());
        VL_STOP_MT("rtl/tb_w8a8_mmio.sv", 112, "", false);
    }
    VL_WRITEF_NX("PASS - MMIO wrapper matches the golden vectors\n",0);
    VL_FINISH_MT("rtl/tb_w8a8_mmio.sv", 114, "");
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtb_w8a8_mmio___024root___dump_triggers__act(Vtb_w8a8_mmio___024root* vlSelf);
#endif  // VL_DEBUG

void Vtb_w8a8_mmio___024root___eval_triggers__act(Vtb_w8a8_mmio___024root* vlSelf) {
    (void)vlSelf;  // Prevent unused variable warning
    Vtb_w8a8_mmio__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtb_w8a8_mmio___024root___eval_triggers__act\n"); );
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.__VactTriggered.set(0U, ((IData)(vlSelfRef.tb_w8a8_mmio__DOT__clk) 
                                       & (~ (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__clk__0))));
    vlSelfRef.__VactTriggered.set(1U, ((~ (IData)(vlSelfRef.tb_w8a8_mmio__DOT__rst_n)) 
                                       & (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__rst_n__0)));
    vlSelfRef.__VactTriggered.set(2U, ((~ (IData)(vlSelfRef.tb_w8a8_mmio__DOT__clk)) 
                                       & (IData)(vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__clk__0)));
    vlSelfRef.__VactTriggered.set(3U, vlSelfRef.__VdlySched.awaitingCurrentTime());
    vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__clk__0 
        = vlSelfRef.tb_w8a8_mmio__DOT__clk;
    vlSelfRef.__Vtrigprevexpr___TOP__tb_w8a8_mmio__DOT__rst_n__0 
        = vlSelfRef.tb_w8a8_mmio__DOT__rst_n;
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtb_w8a8_mmio___024root___dump_triggers__act(vlSelf);
    }
#endif
}
