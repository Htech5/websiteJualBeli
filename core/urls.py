from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("pembelian/", views.purchase_list, name="purchases"),
    path("pembelian/edit/<int:pk>/", views.purchase_edit, name="purchase_edit"),   # ✅ tambah
    path("pembelian/hapus/<int:pk>/", views.purchase_delete, name="purchase_delete"),

    path("penjualan/", views.sale_list, name="sales"),
    path("penjualan/edit/<int:pk>/", views.sale_edit, name="sale_edit"),           # ✅ tambah
    path("penjualan/hapus/<int:pk>/", views.sale_delete, name="sale_delete"),

    path("retur/", views.return_list, name="returns"),
    path("retur/edit/<int:pk>/", views.return_edit, name="return_edit"),           # ✅ tambah
    path("retur/hapus/<int:pk>/", views.return_delete, name="return_delete"),

    path("journalling/", views.journal_list, name="journals"),
    path("journalling/edit/<int:pk>/", views.journal_edit, name="journal_edit"),   # ✅ tambah
    path("journalling/hapus/<int:pk>/", views.journal_delete, name="journal_delete"),

    path("laporan/", views.report_view, name="report"),
]