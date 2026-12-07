# مكتبة ipysigma للغة APL

مكتبة ipysigma للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ipysigma`.

## التثبيت

```
عمار مكتبة تحميل ipysigma
```

أو من داخل مشروعك:

```apl
استورد ipysigma
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ipysigma`، فلازم تكون متسطبة:

```
pip install ipysigma
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 70، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبيسيجما_جريد_سيجما_جريد` | `ipysigma.grid.SigmaGrid` | دالة |
| `يبيسيجما_جريد_سيجما_جريد_أضف` | `ipysigma.grid.SigmaGrid.add` | دالة |
| `يبيسيجما_جيكسف_بروسيس_نود_جيكسف_فيز` | `ipysigma.gexf.process_node_gexf_viz` | دالة |
| `يبيسيجما_جيكسف_بروسيس_يدج_جيكسف_فيز` | `ipysigma.gexf.process_edge_gexf_viz` | دالة |
| `يبيسيجما_جيكسف_يكستراكت_رجبا_فروم_فيز` | `ipysigma.gexf.extract_rgba_from_viz` | دالة |
| `يبيسيجما_سيجما_سيجما` | `ipysigma.sigma.Sigma` | دالة |
| `يبيسيجما_سيجما_سيجما_إلى_هتمل` | `ipysigma.sigma.Sigma.to_html` | دالة |
| `يبيسيجما_سيجما_سيجما_اكتب_هتمل` | `ipysigma.sigma.Sigma.write_html` | دالة |
| `يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_نود` | `ipysigma.sigma.Sigma.get_selected_node` | دالة |
| `يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_نود_كاتيجوري_قيم` | `ipysigma.sigma.Sigma.get_selected_node_category_values` | دالة |
| `يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_يدج` | `ipysigma.sigma.Sigma.get_selected_edge` | دالة |
| `يبيسيجما_سيجما_سيجما_جلب_سيليكتيد_يدج_كاتيجوري_قيم` | `ipysigma.sigma.Sigma.get_selected_edge_category_values` | دالة |
| `يبيسيجما_سيجما_سيجما_جلب_كاميرا_حالة` | `ipysigma.sigma.Sigma.get_camera_state` | دالة |
| `يبيسيجما_سيجما_سيجما_جلب_لياوت` | `ipysigma.sigma.Sigma.get_layout` | دالة |
| `يبيسيجما_سيجما_سيجما_ريندير_سنابشوت` | `ipysigma.sigma.Sigma.render_snapshot` | دالة |
| `يبيسيجما_سيجما_سيجما_ضبط_ديفاولتس` | `ipysigma.sigma.Sigma.set_defaults` | دالة |
| `يبيسيجما_شيم_هل_نان` | `ipysigma.shim.is_nan` | دالة |
| `يبيسيجما_وتيلس_بريتي_برينت_صحيح` | `ipysigma.utils.pretty_print_int` | دالة |
| `يبيسيجما_وتيلس_بريتي_برينت_نوع_اسم` | `ipysigma.utils.pretty_print_type_name` | دالة |
| `يبيسيجما_وتيلس_تشيك_زينديكس_صحيح_ريتورن` | `ipysigma.utils.check_zindex_int_return` | دالة |
| `يبيسيجما_وتيلس_رتّب_عناصر_بير_زينديكس` | `ipysigma.utils.sort_items_per_zindex` | دالة |
| `يبيسيجما_وتيلس_ريسولف_باليت` | `ipysigma.utils.resolve_palette` | دالة |
| `يبيسيجما_وتيلس_ريسولف_سكال` | `ipysigma.utils.resolve_scale` | دالة |
| `يبيسيجما_وتيلس_ريسولف_فاريابل` | `ipysigma.utils.resolve_variable` | دالة |
| `يبيسيجما_وتيلس_ريسولف_مدى` | `ipysigma.utils.resolve_range` | دالة |
| `يبيسيجما_وتيلس_ريسولف_ميتريكس` | `ipysigma.utils.resolve_metrics` | دالة |
| `يبيسيجما_وتيلس_عدد_اريتي` | `ipysigma.utils.count_arity` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير` | `ipysigma.utils.VisualVariableBuilder` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد` | `ipysigma.utils.VisualVariableBuilder.build` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد_راو` | `ipysigma.utils.VisualVariableBuilder.build_raw` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد_كاتيجوريكال_ور_كونتينواوس` | `ipysigma.utils.VisualVariableBuilder.build_categorical_or_continuous` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_بويلد_كونتينواوس` | `ipysigma.utils.VisualVariableBuilder.build_continuous` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_تيمبلات` | `ipysigma.utils.VisualVariableBuilder.template` | دالة |
| `يبيسيجما_وتيلس_فيسوال_فاريابل_بويلدير_جلب_افتراضي` | `ipysigma.utils.VisualVariableBuilder.get_default` | دالة |
| `يبيسيجما_وتيلس_فيكس_عناصر_فور_جسون_سيرياليزاتيون` | `ipysigma.utils.fix_items_for_json_serialization` | دالة |
| `يبيسيجما_وتيلس_هل_قسّم` | `ipysigma.utils.is_partition` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك` | `ipysigma.interfaces.IPySigmaGraphInterface` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_اسم` | `ipysigma.interfaces.IPySigmaGraphInterface.name` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_حجم` | `ipysigma.interfaces.IPySigmaGraphInterface.size` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_نوديس` | `ipysigma.interfaces.IPySigmaGraphInterface.nodes` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_هل_ديريكتيد` | `ipysigma.interfaces.IPySigmaGraphInterface.is_directed` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_هل_مولتي` | `ipysigma.interfaces.IPySigmaGraphInterface.is_multi` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_وردير` | `ipysigma.interfaces.IPySigmaGraphInterface.order` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_يدجيس` | `ipysigma.interfaces.IPySigmaGraphInterface.edges` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_بي_سيجما_جراف_ينتيرفاك_يملك_يدج` | `ipysigma.interfaces.IPySigmaGraphInterface.has_edge` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك` | `ipysigma.interfaces.IGraphInterface` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_اسم` | `ipysigma.interfaces.IGraphInterface.name` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_حجم` | `ipysigma.interfaces.IGraphInterface.size` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_نوديس` | `ipysigma.interfaces.IGraphInterface.nodes` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_هل_ديريكتيد` | `ipysigma.interfaces.IGraphInterface.is_directed` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_هل_مولتي` | `ipysigma.interfaces.IGraphInterface.is_multi` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_وردير` | `ipysigma.interfaces.IGraphInterface.order` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_يدجيس` | `ipysigma.interfaces.IGraphInterface.edges` | دالة |
| `يبيسيجما_ينتيرفاسيس_I_جراف_ينتيرفاك_يملك_يدج` | `ipysigma.interfaces.IGraphInterface.has_edge` | دالة |
| `يبيسيجما_ينتيرفاسيس_تشيك_جراف_هل_فاليد` | `ipysigma.interfaces.check_graph_is_valid` | دالة |
| `يبيسيجما_ينتيرفاسيس_جلب_جراف_ينتيرفاك` | `ipysigma.interfaces.get_graph_interface` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك` | `ipysigma.interfaces.NetworkxInterface` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_اسم` | `ipysigma.interfaces.NetworkxInterface.name` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_حجم` | `ipysigma.interfaces.NetworkxInterface.size` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_نوديس` | `ipysigma.interfaces.NetworkxInterface.nodes` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_هل_ديريكتيد` | `ipysigma.interfaces.NetworkxInterface.is_directed` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_هل_مولتي` | `ipysigma.interfaces.NetworkxInterface.is_multi` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_وردير` | `ipysigma.interfaces.NetworkxInterface.order` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_يدجيس` | `ipysigma.interfaces.NetworkxInterface.edges` | دالة |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينتيرفاك_يملك_يدج` | `ipysigma.interfaces.NetworkxInterface.has_edge` | دالة |
| `يبيسيجما_ينتيرفاسيس_هل_فاليد_جراف` | `ipysigma.interfaces.is_valid_graph` | دالة |
| `يبيسيجما_ينتيرفاسيس_هل_نيتوركس_جراف` | `ipysigma.interfaces.is_networkx_graph` | دالة |
| `يبيسيجما_ينتيرفاسيس_هل_نيتوركس_ديجري_عرض` | `ipysigma.interfaces.is_networkx_degree_view` | دالة |
| `يبيسيجما_ينتيرفاسيس_هل_يجراف_جراف` | `ipysigma.interfaces.is_igraph_graph` | دالة |
| `يبيسيجما_ينتيرفاسيس_هل_يجراف_فيرتيكس_كلوستيرينج` | `ipysigma.interfaces.is_igraph_vertex_clustering` | دالة |
| `يبيسيجما_سيجما_MIN_هيغت` | `ipysigma.sigma.MIN_HEIGHT` | ثابت |
| `يبيسيجما_سيجما_افتراضي_EDGE_COLOR` | `ipysigma.sigma.DEFAULT_EDGE_COLOR` | ثابت |
| `يبيسيجما_سيجما_افتراضي_EDGE_كورفينيس` | `ipysigma.sigma.DEFAULT_EDGE_CURVENESS` | ثابت |
| `يبيسيجما_سيجما_افتراضي_LABEL_FONT` | `ipysigma.sigma.DEFAULT_LABEL_FONT` | ثابت |
| `يبيسيجما_سيجما_افتراضي_MAX_كاتيجوريكال_كولورس` | `ipysigma.sigma.DEFAULT_MAX_CATEGORICAL_COLORS` | ثابت |
| `يبيسيجما_سيجما_افتراضي_NODE_COLOR` | `ipysigma.sigma.DEFAULT_NODE_COLOR` | ثابت |
| `يبيسيجما_سيجما_افتراضي_NODE_HALO_COLOR` | `ipysigma.sigma.DEFAULT_NODE_HALO_COLOR` | ثابت |
| `يبيسيجما_سيجما_افتراضي_NODE_LABEL_COLOR` | `ipysigma.sigma.DEFAULT_NODE_LABEL_COLOR` | ثابت |
| `يبيسيجما_سيجما_افتراضي_NODE_LABEL_SIZE` | `ipysigma.sigma.DEFAULT_NODE_LABEL_SIZE` | ثابت |
| `يبيسيجما_سيجما_افتراضي_NODE_بوردير_SIZE` | `ipysigma.sigma.DEFAULT_NODE_BORDER_SIZE` | ثابت |
| `يبيسيجما_سيجما_افتراضي_NODE_بيكتوجرام_COLOR` | `ipysigma.sigma.DEFAULT_NODE_PICTOGRAM_COLOR` | ثابت |
| `يبيسيجما_سيجما_افتراضي_باكجراوند_COLOR` | `ipysigma.sigma.DEFAULT_BACKGROUND_COLOR` | ثابت |
| `يبيسيجما_سيجما_افتراضي_هيغت` | `ipysigma.sigma.DEFAULT_HEIGHT` | ثابت |
| `يبيسيجما_كونستانتس_MIN_هيغت` | `ipysigma.constants.MIN_HEIGHT` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_EDGE_COLOR` | `ipysigma.constants.DEFAULT_EDGE_COLOR` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_EDGE_كورفينيس` | `ipysigma.constants.DEFAULT_EDGE_CURVENESS` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_LABEL_FONT` | `ipysigma.constants.DEFAULT_LABEL_FONT` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_MAX_كاتيجوريكال_كولورس` | `ipysigma.constants.DEFAULT_MAX_CATEGORICAL_COLORS` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_COLOR` | `ipysigma.constants.DEFAULT_NODE_COLOR` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_HALO_COLOR` | `ipysigma.constants.DEFAULT_NODE_HALO_COLOR` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_HALO_SIZE` | `ipysigma.constants.DEFAULT_NODE_HALO_SIZE` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_LABEL_COLOR` | `ipysigma.constants.DEFAULT_NODE_LABEL_COLOR` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_LABEL_SIZE` | `ipysigma.constants.DEFAULT_NODE_LABEL_SIZE` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_بوردير_SIZE` | `ipysigma.constants.DEFAULT_NODE_BORDER_SIZE` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_NODE_بيكتوجرام_COLOR` | `ipysigma.constants.DEFAULT_NODE_PICTOGRAM_COLOR` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_باكجراوند_COLOR` | `ipysigma.constants.DEFAULT_BACKGROUND_COLOR` | ثابت |
| `يبيسيجما_كونستانتس_افتراضي_هيغت` | `ipysigma.constants.DEFAULT_HEIGHT` | ثابت |
| `يبيسيجما_وتيلس_افتراضي_EDGE_كورفينيس` | `ipysigma.utils.DEFAULT_EDGE_CURVENESS` | ثابت |
| `يبيسيجما_وتيلس_افتراضي_NODE_LABEL_COLOR` | `ipysigma.utils.DEFAULT_NODE_LABEL_COLOR` | ثابت |
| `يبيسيجما_وتيلس_افتراضي_NODE_LABEL_SIZE` | `ipysigma.utils.DEFAULT_NODE_LABEL_SIZE` | ثابت |
| `يبيسيجما_وتيلس_افتراضي_NODE_بيكتوجرام_COLOR` | `ipysigma.utils.DEFAULT_NODE_PICTOGRAM_COLOR` | ثابت |
| `يبيسيجما_ينتيرفاسيس_نيتوركس_ينستاليد` | `ipysigma.interfaces.NETWORKX_INSTALLED` | ثابت |
| `يبيسيجما_ينتيرفاسيس_يجراف_ينستاليد` | `ipysigma.interfaces.IGRAPH_INSTALLED` | ثابت |
