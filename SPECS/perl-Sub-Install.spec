# RU: Опциональные тесты (включаются только если явно разрешены).
# EN: Optional tests (enabled only when explicitly allowed).
%bcond_with perl_Sub_Install_enables_optional_test

Name:           perl-Sub-Install
Version:        0.929
Release:        1%{?dist}
Summary:        Install subroutines into packages easily
Summary(ru):    Установка подпрограмм в пакеты без грязных хаков

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Sub-Install
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Sub-Install-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(B)
BuildRequires:  perl(Carp)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.78
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(warnings)

%if %{with perl_Sub_Install_enables_optional_test}
# RU: Опциональные тесты: подтягиваем только если включено.
# EN: Optional tests: pull only when enabled.
# Test::Output -> Sub::Exporter -> Sub::Install
BuildRequires:  perl(Test::Output)
%endif

# RU: Явные runtime-зависимости (не полагаемся только на автогенераторы).
# EN: Explicit runtime deps (do not rely solely on auto-generators).
Requires:       perl(B)
Requires:       perl(Carp)
Requires:       perl(Scalar::Util)

%description
Sub::Install makes it easy to install subroutines into packages without the
unsightly mess of turning off strict or manually manipulating typeglobs in ways
that are hard to read and maintain. A common use case is generating functions
and injecting them into another namespace in a clean and predictable way.

%description -l ru
Sub::Install упрощает установку (подмешивание) подпрограмм в пакеты Perl без
грязных приёмов вроде отключения strict или ручной работы с typeglob’ами, из-за
которых код становится трудно читать и сопровождать. Типичный сценарий —
генерация функций и их “инъекция” в чужое namespace аккуратным и предсказуемым
способом.

%prep
%setup -q -n Sub-Install-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.929-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
