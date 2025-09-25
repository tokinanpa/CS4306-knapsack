{
  description = "Implementation and comparison of Knapsack algorithms";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
    nix-systems.url = "github:nix-systems/default";
  };

  outputs =
    { nixpkgs, nix-systems, ... }:
    let
      inherit (nixpkgs) lib;
      forAllSystems = lib.genAttrs (import nix-systems);
    in
    {
      devShells = forAllSystems (
        system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
          pythonPackages = pkgs.python313Packages;
        in
        {
          default = pkgs.mkShell {
            packages = with pkgs; [
              pythonPackages.python
              pythonPackages.python-lsp-server
              uv
            ];

            shellHook = ''
              unset PYTHONPATH
              uv sync
              . .venv/bin/activate
            '';
          };
        }
      );
    };
}
