"""مولّد تلقائياً — مكتبة ipysigma لـ APL.

مكتبة ipysigma للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipysigma، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYSIGMA_FUNCS = {
    "يبيسيجما_جريد_سيجما_جريد": "ipysigma.grid.SigmaGrid",
    "يبيسيجما_جريد_سيجما_جريد_أضف": "ipysigma.grid.SigmaGrid.add",
    "يبيسيجما_جيكسف_بروسيس_نود_جيكسف_فيز": "ipysigma.gexf.process_node_gexf_viz",
    "يبيسيجما_جيكسف_بروسيس_يدج_جيكسف_فيز": "ipysigma.gexf.process_edge_gexf_viz",
    "يبيسيجما_جيكسف_يكستراكت_رجبا_فروم_فيز": "ipysigma.gexf.extract_rgba_from_viz",
    "يبيسيجما_سيجما_سيجما": "ipysigma.sigma.Sigma",
    "يبيسيجما_سيجما_سيجما_إلى_هتمل": "ipysigma.sigma.Sigma.to_html",
    "يبيسيجما_سيجما_سيجما_اكتب_هتمل": "ipysigma.sigma.Sigma.write_html",
    "يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_نود": "ipysigma.sigma.Sigma.get_selected_node",
    "يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_نود_كاتيجوري_قيم": "ipysigma.sigma.Sigma.get_selected_node_category_values",
    "يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_يدج": "ipysigma.sigma.Sigma.get_selected_edge",
    "يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_يدج_كاتيجوري_قيم": "ipysigma.sigma.Sigma.get_selected_edge_category_values",
    "يبيسيجما_سيجما_سيجما_جلب_كاميرا_حالة": "ipysigma.sigma.Sigma.get_camera_state",
    "يبيسيجما_سيجما_سيجما_جلب_لياوت": "ipysigma.sigma.Sigma.get_layout",
    "يبيسيجما_سيجما_سيجما_ريندير_سنابشوت": "ipysigma.sigma.Sigma.render_snapshot",
    "يبيسيجما_سيجما_سيجما_ضبط_ديفاولتس": "ipysigma.sigma.Sigma.set_defaults",
    "يبيسيجما_شيم_هل_نان": "ipysigma.shim.is_nan",
    "يبيسيجما_وتيلس_بريتي_برينت_صحيح": "ipysigma.utils.pretty_print_int",
    "يبيسيجما_وتيلس_بريتي_برينت_نوع_اسم": "ipysigma.utils.pretty_print_type_name",
    "يبيسيجما_وتيلس_تشيك_زينديكس_صحيح_ريتورن": "ipysigma.utils.check_zindex_int_return",
    "يبيسيجما_وتيلس_رتّب_عناصر_بير_زينديكس": "ipysigma.utils.sort_items_per_zindex",
    "يبيسيجما_وتيلس_ريسولف_باليت": "ipysigma.utils.resolve_palette",
    "يبيسيجما_وتيلس_ريسولف_سكال": "ipysigma.utils.resolve_scale",
    "يبيسيجما_وتيلس_ريسولف_فاريابل": "ipysigma.utils.resolve_variable",
    "يبيسيجما_وتيلس_ريسولف_مدى": "ipysigma.utils.resolve_range",
    "يبيسيجما_وتيلس_ريسولف_ميتريكس": "ipysigma.utils.resolve_metrics",
    "يبيسيجما_وتيلس_عدد_اريتي": "ipysigma.utils.count_arity",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير": "ipysigma.utils.VisualVariableBuilder",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد": "ipysigma.utils.VisualVariableBuilder.build",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد_راو": "ipysigma.utils.VisualVariableBuilder.build_raw",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد_كاتيجوريكال_ور_كونتينواوس": "ipysigma.utils.VisualVariableBuilder.build_categorical_or_continuous",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد_كونتينواوس": "ipysigma.utils.VisualVariableBuilder.build_continuous",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_تيمبلات": "ipysigma.utils.VisualVariableBuilder.template",
    "يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_جلب_افتراضي": "ipysigma.utils.VisualVariableBuilder.get_default",
    "يبيسيجما_وتيلس_فيكس_عناصر_فور_جسون_سيرياليزاتيون": "ipysigma.utils.fix_items_for_json_serialization",
    "يبيسيجما_وتيلس_هل_قسّم": "ipysigma.utils.is_partition",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك": "ipysigma.interfaces.IPySigmaGraphInterface",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_اسم": "ipysigma.interfaces.IPySigmaGraphInterface.name",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_حجم": "ipysigma.interfaces.IPySigmaGraphInterface.size",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_نوديس": "ipysigma.interfaces.IPySigmaGraphInterface.nodes",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_هل_ديريكتيد": "ipysigma.interfaces.IPySigmaGraphInterface.is_directed",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_هل_مولتي": "ipysigma.interfaces.IPySigmaGraphInterface.is_multi",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_وردير": "ipysigma.interfaces.IPySigmaGraphInterface.order",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_يدجيس": "ipysigma.interfaces.IPySigmaGraphInterface.edges",
    "يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_يملك_يدج": "ipysigma.interfaces.IPySigmaGraphInterface.has_edge",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك": "ipysigma.interfaces.IGraphInterface",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_اسم": "ipysigma.interfaces.IGraphInterface.name",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_حجم": "ipysigma.interfaces.IGraphInterface.size",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_نوديس": "ipysigma.interfaces.IGraphInterface.nodes",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_هل_ديريكتيد": "ipysigma.interfaces.IGraphInterface.is_directed",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_هل_مولتي": "ipysigma.interfaces.IGraphInterface.is_multi",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_وردير": "ipysigma.interfaces.IGraphInterface.order",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_يدجيس": "ipysigma.interfaces.IGraphInterface.edges",
    "يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_يملك_يدج": "ipysigma.interfaces.IGraphInterface.has_edge",
    "يبيسيجما_ينتيرفاسيس_تشيك_جراف_هل_فاليد": "ipysigma.interfaces.check_graph_is_valid",
    "يبيسيجما_ينتيرفاسيس_جلب_جراف_ينتيرفاك": "ipysigma.interfaces.get_graph_interface",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك": "ipysigma.interfaces.NetworkxInterface",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_اسم": "ipysigma.interfaces.NetworkxInterface.name",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_حجم": "ipysigma.interfaces.NetworkxInterface.size",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_نوديس": "ipysigma.interfaces.NetworkxInterface.nodes",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_هل_ديريكتيد": "ipysigma.interfaces.NetworkxInterface.is_directed",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_هل_مولتي": "ipysigma.interfaces.NetworkxInterface.is_multi",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_وردير": "ipysigma.interfaces.NetworkxInterface.order",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_يدجيس": "ipysigma.interfaces.NetworkxInterface.edges",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_يملك_يدج": "ipysigma.interfaces.NetworkxInterface.has_edge",
    "يبيسيجما_ينتيرفاسيس_هل_فاليد_جراف": "ipysigma.interfaces.is_valid_graph",
    "يبيسيجما_ينتيرفاسيس_هل_نيتوركس_جراف": "ipysigma.interfaces.is_networkx_graph",
    "يبيسيجما_ينتيرفاسيس_هل_نيتوركس_ديجري_عرض": "ipysigma.interfaces.is_networkx_degree_view",
    "يبيسيجما_ينتيرفاسيس_هل_يجراف_جراف": "ipysigma.interfaces.is_igraph_graph",
    "يبيسيجما_ينتيرفاسيس_هل_يجراف_فيرتيكس_كلوستيرينج": "ipysigma.interfaces.is_igraph_vertex_clustering",
}

IPYSIGMA_CONSTS = {
    "يبيسيجما_سيجما_MIN_هيغت": "ipysigma.sigma.MIN_HEIGHT",
    "يبيسيجما_سيجما_افتراضي_EDGE_COLOR": "ipysigma.sigma.DEFAULT_EDGE_COLOR",
    "يبيسيجما_سيجما_افتراضي_EDGE_كورفينيس": "ipysigma.sigma.DEFAULT_EDGE_CURVENESS",
    "يبيسيجما_سيجما_افتراضي_LABEL_FONT": "ipysigma.sigma.DEFAULT_LABEL_FONT",
    "يبيسيجما_سيجما_افتراضي_MAX_كاتيجوريكال_كولورس": "ipysigma.sigma.DEFAULT_MAX_CATEGORICAL_COLORS",
    "يبيسيجما_سيجما_افتراضي_NODE_COLOR": "ipysigma.sigma.DEFAULT_NODE_COLOR",
    "يبيسيجما_سيجما_افتراضي_NODE_HALO_COLOR": "ipysigma.sigma.DEFAULT_NODE_HALO_COLOR",
    "يبيسيجما_سيجما_افتراضي_NODE_LABEL_COLOR": "ipysigma.sigma.DEFAULT_NODE_LABEL_COLOR",
    "يبيسيجما_سيجما_افتراضي_NODE_LABEL_SIZE": "ipysigma.sigma.DEFAULT_NODE_LABEL_SIZE",
    "يبيسيجما_سيجما_افتراضي_NODE_بوردير_SIZE": "ipysigma.sigma.DEFAULT_NODE_BORDER_SIZE",
    "يبيسيجما_سيجما_افتراضي_NODE_بيكتوجرام_COLOR": "ipysigma.sigma.DEFAULT_NODE_PICTOGRAM_COLOR",
    "يبيسيجما_سيجما_افتراضي_باكجراوند_COLOR": "ipysigma.sigma.DEFAULT_BACKGROUND_COLOR",
    "يبيسيجما_سيجما_افتراضي_هيغت": "ipysigma.sigma.DEFAULT_HEIGHT",
    "يبيسيجما_كونستانتس_MIN_هيغت": "ipysigma.constants.MIN_HEIGHT",
    "يبيسيجما_كونستانتس_افتراضي_EDGE_COLOR": "ipysigma.constants.DEFAULT_EDGE_COLOR",
    "يبيسيجما_كونستانتس_افتراضي_EDGE_كورفينيس": "ipysigma.constants.DEFAULT_EDGE_CURVENESS",
    "يبيسيجما_كونستانتس_افتراضي_LABEL_FONT": "ipysigma.constants.DEFAULT_LABEL_FONT",
    "يبيسيجما_كونستانتس_افتراضي_MAX_كاتيجوريكال_كولورس": "ipysigma.constants.DEFAULT_MAX_CATEGORICAL_COLORS",
    "يبيسيجما_كونستانتس_افتراضي_NODE_COLOR": "ipysigma.constants.DEFAULT_NODE_COLOR",
    "يبيسيجما_كونستانتس_افتراضي_NODE_HALO_COLOR": "ipysigma.constants.DEFAULT_NODE_HALO_COLOR",
    "يبيسيجما_كونستانتس_افتراضي_NODE_HALO_SIZE": "ipysigma.constants.DEFAULT_NODE_HALO_SIZE",
    "يبيسيجما_كونستانتس_افتراضي_NODE_LABEL_COLOR": "ipysigma.constants.DEFAULT_NODE_LABEL_COLOR",
    "يبيسيجما_كونستانتس_افتراضي_NODE_LABEL_SIZE": "ipysigma.constants.DEFAULT_NODE_LABEL_SIZE",
    "يبيسيجما_كونستانتس_افتراضي_NODE_بوردير_SIZE": "ipysigma.constants.DEFAULT_NODE_BORDER_SIZE",
    "يبيسيجما_كونستانتس_افتراضي_NODE_بيكتوجرام_COLOR": "ipysigma.constants.DEFAULT_NODE_PICTOGRAM_COLOR",
    "يبيسيجما_كونستانتس_افتراضي_باكجراوند_COLOR": "ipysigma.constants.DEFAULT_BACKGROUND_COLOR",
    "يبيسيجما_كونستانتس_افتراضي_هيغت": "ipysigma.constants.DEFAULT_HEIGHT",
    "يبيسيجما_وتيلس_افتراضي_EDGE_كورفينيس": "ipysigma.utils.DEFAULT_EDGE_CURVENESS",
    "يبيسيجما_وتيلس_افتراضي_NODE_LABEL_COLOR": "ipysigma.utils.DEFAULT_NODE_LABEL_COLOR",
    "يبيسيجما_وتيلس_افتراضي_NODE_LABEL_SIZE": "ipysigma.utils.DEFAULT_NODE_LABEL_SIZE",
    "يبيسيجما_وتيلس_افتراضي_NODE_بيكتوجرام_COLOR": "ipysigma.utils.DEFAULT_NODE_PICTOGRAM_COLOR",
    "يبيسيجما_ينتيرفاسيس_نيتوركس_ينستاليد": "ipysigma.interfaces.NETWORKX_INSTALLED",
    "يبيسيجما_ينتيرفاسيس_يجراف_ينستاليد": "ipysigma.interfaces.IGRAPH_INSTALLED",
}

IMPORT_MODULES = ['ipysigma', 'ipysigma.constants', 'ipysigma.gexf', 'ipysigma.grid', 'ipysigma.interfaces', 'ipysigma.shim', 'ipysigma.sigma', 'ipysigma.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ipysigma)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYSIGMA_HELP = [
    "# ipysigma - مكتبة ipysigma للغة APL",
]

_IPYSIGMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipysigma_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYSIGMA_CONSTS:
        return IPYSIGMA_CONSTS[word]
    if word in IPYSIGMA_FUNCS:
        return IPYSIGMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYSIGMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYSIGMA_TOKEN.sub(_ipysigma_replace, text)
