%define debug_package %{nil}

%global submodule_3rd_EmmyLuaCodeStyle 8c4289b7617ccdb0b247a6171f111f28ac7ae969
%global submodule_3rd_bee_lua          f55b6988e8d9564816a555118b0e76564ef9a283
%global submodule_3rd_json_lua         08095fd2cdfde8f49a5f5b54b35ec7b3d4906a36
%global submodule_3rd_love_api         853639288547618dece86c3a8e52348fe304eba2
%global submodule_3rd_lovr_api         e89c753e1c2849b7533481fcf058095f8e050b9f
%global submodule_3rd_lpeglabel        912b0b9e8641074408ffc2259e069b188e0c717b
%global submodule_3rd_luamake          4c4bd16c9b0c1d773402fc15c76367f7899a1f91
%global submodule_meta_3rd_Cocos4_0    c0b2259e0d367561fd4563ae114b029b4dfe3a8f
%global submodule_meta_3rd_Defold      05379b40fb3084d82f7270475e42da8d521c4dae
%global submodule_meta_3rd_Jass        80d85cbbfd8ae2473fb39c7df4be814602f5bc4f
%global submodule_meta_3rd_OpenResty   3bec36f0f645bb38b3c8208990d5c36feb66ce3d
%global submodule_meta_3rd_bee         c8ce19fd5536a7e98ef186d1d75825f0bb8c9216
%global submodule_meta_3rd_busted      5ed85d0e016a5eb5eca097aa52905eedf1b180f1
%global submodule_meta_3rd_ffi_reflect e9037efca4021a15552b281f5e91418afd370d8f
%global submodule_meta_3rd_lfs         9b5cfc15be744c829c66519cb11e49669ae7e39b
%global submodule_meta_3rd_love2d      98f7684525a6e866ffa6df449b7aef406a807dae
%global submodule_meta_3rd_lovr        3ba215f98e1647111b50b311d45c31338fdc615f
%global submodule_meta_3rd_luaecs      21192fbdccc0f140dae2f74f7c3ec7d74e2aadd0
%global submodule_meta_3rd_luassert    d3528bb679302cbfdedefabb37064515ab95f7b9
%global submodule_meta_3rd_luv         3615eb12c94a7cfa7184b8488cf908abb5e94c9c
%global submodule_meta_3rd_skynet      afa6717ac4f71e42012fa2ebf4b410d04db647ae
%global submodule_3rd_luamake_bee_lua  466c4f071a17ab7c31e402383b0a2097b03535ba

Name:           lua-language-server
Version:        3.19.2
Release:        2%{?dist}
License:        MIT
URL:            https://luals.github.io/
Source0:        https://github.com/LuaLS/lua-language-server/archive/refs/tags/%version.tar.gz
Source1:        https://github.com/CppCXY/EmmyLuaCodeStyle/archive/%{submodule_3rd_EmmyLuaCodeStyle}.tar.gz
Source2:        https://github.com/actboy168/bee.lua/archive/%{submodule_3rd_bee_lua}.tar.gz
Source3:        https://github.com/actboy168/json.lua/archive/%{submodule_3rd_json_lua}.tar.gz
Source4:        https://github.com/love2d-community/love-api/archive/%{submodule_3rd_love_api}.tar.gz
Source5:        https://github.com/bjornbytes/lovr-docs/archive/%{submodule_3rd_lovr_api}.tar.gz
Source6:        https://github.com/sqmedeiros/lpeglabel/archive/%{submodule_3rd_lpeglabel}.tar.gz
Source7:        https://github.com/actboy168/luamake/archive/%{submodule_3rd_luamake}.tar.gz
Source8:        https://github.com/LuaCATS/cocos4.0/archive/%{submodule_meta_3rd_Cocos4_0}.tar.gz
Source9:        https://github.com/LuaCATS/defold/archive/%{submodule_meta_3rd_Defold}.tar.gz
Source10:       https://github.com/LuaCATS/jass/archive/%{submodule_meta_3rd_Jass}.tar.gz
Source11:       https://github.com/LuaCATS/openresty/archive/%{submodule_meta_3rd_OpenResty}.tar.gz
Source12:       https://github.com/LuaCATS/bee/archive/%{submodule_meta_3rd_bee}.tar.gz
Source13:       https://github.com/LuaCATS/busted/archive/%{submodule_meta_3rd_busted}.tar.gz
Source14:       https://github.com/LuaCATS/ffi-reflect/archive/%{submodule_meta_3rd_ffi_reflect}.tar.gz
Source15:       https://github.com/LuaCATS/luafilesystem/archive/%{submodule_meta_3rd_lfs}.tar.gz
Source16:       https://github.com/LuaCATS/love2d/archive/%{submodule_meta_3rd_love2d}.tar.gz
Source17:       https://github.com/LuaCATS/lovr/archive/%{submodule_meta_3rd_lovr}.tar.gz
Source18:       https://github.com/LuaCATS/luaecs/archive/%{submodule_meta_3rd_luaecs}.tar.gz
Source19:       https://github.com/LuaCATS/luassert/archive/%{submodule_meta_3rd_luassert}.tar.gz
Source20:       https://github.com/LuaCATS/luv/archive/%{submodule_meta_3rd_luv}.tar.gz
Source21:       https://github.com/LuaCATS/skynet/archive/%{submodule_meta_3rd_skynet}.tar.gz
Source22:       https://github.com/actboy168/bee.lua/archive/%{submodule_3rd_luamake_bee_lua}.tar.gz
Summary:        A language server that offers Lua language support

BuildRequires:  gcc-c++ make ninja-build glibc lua gcc cmake libstdc++-devel libstdc++-static libcxx libcxx-devel

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
A language server that offers Lua language support - programmed in Lua.

%prep
%autosetup -C
%submodule_setup 3rd/EmmyLuaCodeStyle
%submodule_setup 3rd/bee.lua
%submodule_setup 3rd/json.lua
%submodule_setup 3rd/love-api
%submodule_setup 3rd/lovr-api
%submodule_setup 3rd/lpeglabel
%submodule_setup 3rd/luamake
%submodule_setup meta/3rd/Cocos4.0
%submodule_setup meta/3rd/Defold
%submodule_setup meta/3rd/Jass
%submodule_setup meta/3rd/OpenResty
%submodule_setup meta/3rd/bee
%submodule_setup meta/3rd/busted
%submodule_setup meta/3rd/ffi-reflect
%submodule_setup meta/3rd/lfs
%submodule_setup meta/3rd/love2d
%submodule_setup meta/3rd/lovr
%submodule_setup meta/3rd/luaecs
%submodule_setup meta/3rd/luassert
%submodule_setup meta/3rd/luv
%submodule_setup meta/3rd/skynet
mkdir -p 3rd/luamake/bee.lua
tar -xzf %{SOURCE22} -C 3rd/luamake/bee.lua --strip-components=1

%build
# The funny
chmod +x make.sh
./make.sh

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_libexecdir}/%{name}/
mkdir -p %{buildroot}%{_datadir}/%{name}/
install -Dm755 bin/lua-language-server %{buildroot}%{_libexecdir}/%{name}/%{name}
install -Dm644 bin/main.lua            %{buildroot}%{_libexecdir}/%{name}/main.lua
install -Dm644 debugger.lua            %{buildroot}%{_libexecdir}/%{name}/debugger.lua
cp -av \
    debugger.lua \
    main.lua \
    locale \
    script \
    meta \
    %{buildroot}%{_datadir}/%{name}/

%{__ln_s} -f %{_libexecdir}/%{name}/main.lua %{buildroot}%{_libexecdir}/main.lua

%files
%license LICENSE
%doc README.md
%{_libexecdir}/main.lua
%{_libexecdir}/%{name}/
%{_datadir}/%{name}/

%changelog
* Sat Dec 12 2026 Owen Zimmerman <owen@fyralabs.com>
- Switch to submodule sources

* Sun Dec 28 2025 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
