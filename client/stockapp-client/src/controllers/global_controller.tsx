import { UserLoggedInModel } from '../models/user_model'
import { createContext, useContext, useState, type ReactNode } from "react";

type UserContextType = {
  user: UserLoggedInModel | null;
  setUser: (user: UserLoggedInModel | null) => void;
};

export const UserContext = createContext<UserContextType | undefined>(undefined);

export function UserProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserLoggedInModel | null>(null);

  return (
    <UserContext.Provider value={{ user, setUser }}>
      {children}
    </UserContext.Provider>
  );
}

export function useUser() {
  const ctx = useContext(UserContext)
  if (!ctx) 
    throw new Error("useUser must be used inside UserProvider")

  console.log("set user")
  console.log(ctx)
  return ctx
}